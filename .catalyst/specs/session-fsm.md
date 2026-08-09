# Specification: Session FSM - Real-time Session Management

**Status**: ACTIVE  
**Phase**: 2 - Ekol Kernels + Session FSM  
**Priority**: P0 (Critical path)  
**Created**: 2026-08-09  
**Version**: 0.1.0

---

## 1. Overview

The Session FSM (Finite State Machine) is the orchestrator that manages the lifecycle of a therapy session. It coordinates:
- Student/AI message exchange via WebSocket
- Kernel selection and execution
- Behavioral metrics collection
- Safety checks and escalation
- Session persistence to PostgreSQL
- Real-time state updates to the frontend

The FSM ensures deterministic behavior regardless of network conditions, provides graceful degradation, and maintains audit trails for research and safety.

### Goals
1. **Real-time Interaction**: Sub-500ms response latency via WebSocket
2. **Resilience**: Handle network drops, API failures gracefully
3. **Safety**: Pause sessions on crisis detection
4. **Auditability**: Every state transition + message logged
5. **Flexibility**: Support different kernel selections, session types

---

## 2. States & Transitions

### Session States

```
            ┌─────────────────────────────────────────┐
            │                                         │
            ▼                                         │
    ┌──────────────┐                                 │
    │  INITIALIZING├──► ERROR (if setup fails)  ────┘
    └──────┬───────┘
           │
           ▼
    ┌──────────────┐
    │  AWAITING_   │◄───────────────────────────────┐
    │  STUDENT     │                                 │
    └──────┬───────┘                                 │
           │                                         │
           │ student_message_received                │
           ▼                                         │
    ┌──────────────┐                                 │
    │  PROCESSING  │                                 │
    └──────┬───────┘                                 │
           │                                         │
           ├─► CRISIS_DETECTED ──► ESCALATED         │
           │                       (human takes over) │
           │                                         │
           ├─► KERNEL_ERROR ──► ERROR               │
           │                                         │
           └─► RESPONSE_READY                        │
               (LLM response generated)              │
               │                                     │
               ▼                                     │
           FIDELITY_CHECK                           │
           (validate response)                       │
               │                                     │
               ├─► FIDELITY_FAIL ──► RESPONSE_REVISED
               │                      (regenerate)   │
               │                                     │
               └─► RESPONSE_VALID                   │
                   │                                 │
                   ▼                                 │
           SENDING_TO_STUDENT                       │
           (WebSocket send)                         │
               │                                     │
               ├─► SEND_FAILED ──► ERROR            │
               │                                     │
               └─► MESSAGE_SENT                     │
                   (stored in DB)                   │
                   │                                 │
                   ▼                                 │
           AWAITING_STUDENT ◄─────────────────────── │
                                                    
[TERMINAL STATES]
    ERROR
    ESCALATED (waiting for human therapist)
    SESSION_ENDED (student initiated)
    SESSION_TIMEOUT (no activity > 30 min)
```

### State Definitions

| State | Duration | Action | Next State |
|-------|----------|--------|-----------|
| **INITIALIZING** | 0-2s | Load student profile, select kernel, init session context | AWAITING_STUDENT or ERROR |
| **AWAITING_STUDENT** | Variable | Wait for WebSocket message with timeout | PROCESSING or SESSION_TIMEOUT |
| **PROCESSING** | 0.5-3s | Run ekol kernel, call LLM, collect metrics | CRISIS_DETECTED, RESPONSE_READY, or KERNEL_ERROR |
| **RESPONSE_READY** | <10ms | Response generated, run fidelity check | FIDELITY_CHECK |
| **FIDELITY_CHECK** | <100ms | Validate approach adherence | FIDELITY_FAIL or RESPONSE_VALID |
| **RESPONSE_REVISED** | 1-2s | Regenerate if fidelity failed | FIDELITY_CHECK (retry) |
| **SENDING_TO_STUDENT** | <500ms | Send via WebSocket | MESSAGE_SENT or SEND_FAILED |
| **MESSAGE_SENT** | <50ms | Log to DB, update metrics | AWAITING_STUDENT |
| **CRISIS_DETECTED** | <100ms | Pause session, alert human | ESCALATED |
| **ESCALATED** | Open-ended | Wait for human therapist takeover | SESSION_ENDED |
| **ERROR** | Terminal | Log error, notify admin | SESSION_ENDED |
| **SESSION_ENDED** | Terminal | Cleanup, archive session | N/A |

---

## 3. Requirements

### Functional Requirements

#### FR-001: Session Initialization
- **Input**: Student ID, selected kernel (or auto-select)
- **Actions**:
  1. Load student profile from PostgreSQL
  2. Retrieve session history (previous conversations)
  3. Initialize SessionContext with student state
  4. Select EkolKernel (if not specified)
  5. Open WebSocket connection
  6. Emit READY to frontend
- **Timeout**: 2 seconds
- **Fallback**: If init fails, transition to ERROR state

**Acceptance Criteria**:
- [ ] Session initialized in <2s
- [ ] Student context available to kernel
- [ ] WebSocket connection stable before READY
- [ ] All required fields in SessionContext

#### FR-002: Message Receiving & Validation
- **Trigger**: WebSocket message from student
- **Validation**:
  - Message not empty
  - Message <5000 chars
  - Session still active (not timed out)
  - Student authenticated
- **Action**: Transition to PROCESSING
- **Reject**: If validation fails, send error message, stay in AWAITING_STUDENT

**Acceptance Criteria**:
- [ ] Validates all message fields
- [ ] Rejects invalid/empty messages
- [ ] Maintains session state on rejection
- [ ] Logs rejected messages for audit

#### FR-003: Kernel Execution
- **Input**: Student message, session context, conversation history
- **Call**: `ekol_kernel.process(message, context, history)`
- **Collect**:
  - AI response text
  - Micro-skill tags
  - Behavioral metrics
  - Fidelity check result
  - Crisis level
- **Timeout**: 3 seconds (LLM + kernel processing)
- **Fallback**: If timeout, retry once; if still fails, transition to KERNEL_ERROR

**Acceptance Criteria**:
- [ ] Kernel executes within timeout
- [ ] All response data captured
- [ ] Metrics collected correctly
- [ ] Crisis detection runs before response sent

#### FR-004: Crisis Detection & Escalation
- **Input**: Student message + AI response
- **Action**: Run crisis_detector.detect(student_message)
- **Levels**:
  - `LOW`: Normal conversation (continue)
  - `MEDIUM`: Elevated concern (flag for review, continue)
  - `HIGH`: Immediate risk (pause session, escalate)
- **High-Risk Actions**:
  1. Pause FSM in ESCALATED state
  2. Send alert to supervising therapist
  3. Log with timestamp + full context
  4. Send message to student: "I'm connecting you with a therapist"
  5. Wait for human takeover

**Acceptance Criteria**:
- [ ] Crisis detection runs on every student message
- [ ] HIGH risk pauses session immediately
- [ ] Alert sent to supervisor within 10s
- [ ] All escalations logged with full context
- [ ] Zero false negatives acceptable

#### FR-005: Fidelity Validation
- **Input**: AI response text + kernel name
- **Call**: `ekol_kernel.validate_fidelity(response)`
- **Check**: Response adheres to approach-specific rules
- **Failure Actions**:
  - Log violation
  - Regenerate response (up to 2 retries)
  - If still fails, send response but flag for manual review
- **Success**: Send response to student

**Acceptance Criteria**:
- [ ] Validator runs before sending response
- [ ] Failed fidelity triggers regeneration
- [ ] Violations logged for quality audit
- [ ] Response sent even if fidelity marginal

#### FR-006: Message Persistence
- **Store** each message pair (student + AI) in PostgreSQL:
  - session_id
  - student_message
  - ai_response
  - kernel_name
  - micro_skills (JSON array)
  - behavioral_metrics (JSON)
  - fidelity_result (JSON)
  - crisis_level
  - timestamp
  - turn_number
- **Async**: Don't block response sending on DB write

**Acceptance Criteria**:
- [ ] All messages persisted within 1s
- [ ] No message loss on network failure
- [ ] DB writes non-blocking
- [ ] Queryable by session/student/kernel

#### FR-007: Session Timeout
- **Timeout Duration**: 30 minutes of inactivity
- **Action**: If no student message in 30 min:
  1. Send reminder message ("Are you still there?")
  2. Wait 5 more minutes
  3. If no response, transition to SESSION_TIMEOUT
  4. Close WebSocket gracefully
  5. Save session state to DB

**Acceptance Criteria**:
- [ ] Timeout timer starts on AWAITING_STUDENT
- [ ] Reminder sent at 25 min mark
- [ ] Session closes at 30 min
- [ ] Session data preserved

#### FR-008: Network Resilience
- **WebSocket Reconnection**:
  - If connection drops, attempt reconnect every 2s (up to 10 retries)
  - Stay in AWAITING_STUDENT during reconnection
  - If reconnect succeeds, resume normally
  - If reconnect fails after 10 retries, transition to ERROR
- **Message Queue**:
  - If message can't send due to network, queue locally
  - Retry when connection restored
  - Max queue size: 50 messages
  - Notify student if queue fills

**Acceptance Criteria**:
- [ ] Handles network drops gracefully
- [ ] Auto-reconnect with exponential backoff
- [ ] Queues messages during disconnect
- [ ] Notifies user of connection status

#### FR-009: Session State Serialization
- **Save** at every state transition:
  - Current state name
  - Session ID
  - Student ID
  - Kernel name
  - Conversation history (last 10 turns)
  - Behavioral metrics aggregate
  - Timestamp
- **Retrieve** on reconnect
- **Use**: Enables resuming interrupted sessions

**Acceptance Criteria**:
- [ ] State serialized on every transition
- [ ] Can restore session from saved state
- [ ] No data loss on disconnect
- [ ] Serialization <100ms

#### FR-010: Event Emission for Frontend
- **Emit WebSocket events** at key transitions:
  - `session_ready` (INITIALIZING → AWAITING_STUDENT)
  - `ai_thinking` (AWAITING_STUDENT → PROCESSING)
  - `ai_response` (MESSAGE_SENT → AWAITING_STUDENT, includes message + metadata)
  - `fidelity_flag` (FIDELITY_FAIL, for transparency)
  - `crisis_detected` (CRISIS_DETECTED, with safe message)
  - `session_timeout_warning` (5 min before timeout)
  - `session_ended` (terminal state)
  - `error` (any ERROR state)
- **Payload**: JSON with metadata (timestamps, kernel, skills, etc.)

**Acceptance Criteria**:
- [ ] Events emitted in real-time
- [ ] Frontend can update UI based on events
- [ ] Payload includes all relevant metadata
- [ ] Events logged for debugging

---

## 4. Technical Design

### File Structure
```
backend/app/session/
├── __init__.py                # Export SessionFSM
├── fsm.py                     # SessionFSM class
├── states.py                  # State definitions + transitions
├── context.py                 # SessionContext data model
├── events.py                  # WebSocket event definitions
├── handlers.py                # State transition handlers
├── websocket_manager.py       # WebSocket connection pooling
└── tests/
    ├── test_fsm.py
    ├── test_transitions.py
    ├── test_crisis_detection.py
    ├── test_network_resilience.py
    └── test_serialization.py
```

### Core Classes

#### SessionContext
```python
from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime

class SessionContext(BaseModel):
    """Session state container."""
    session_id: str                    # UUID
    student_id: str
    kernel_name: str                   # "bdt", "psychodynamic", etc.
    current_state: str                 # FSM state
    conversation_history: List[Message]  # Last 20 turns
    behavioral_metrics: Dict           # Aggregated metrics
    turn_number: int
    started_at: datetime
    last_message_at: datetime
    selected_intervention: Optional[str]  # Optional kernel guidance
    metadata: Dict                     # Custom fields
```

#### SessionFSM
```python
from enum import Enum
from typing import Callable, Dict

class SessionState(Enum):
    """Session FSM states."""
    INITIALIZING = "initializing"
    AWAITING_STUDENT = "awaiting_student"
    PROCESSING = "processing"
    RESPONSE_READY = "response_ready"
    FIDELITY_CHECK = "fidelity_check"
    RESPONSE_REVISED = "response_revised"
    SENDING_TO_STUDENT = "sending_to_student"
    MESSAGE_SENT = "message_sent"
    CRISIS_DETECTED = "crisis_detected"
    ESCALATED = "escalated"
    ERROR = "error"
    SESSION_ENDED = "session_ended"
    SESSION_TIMEOUT = "session_timeout"

class SessionFSM:
    """Finite state machine for session management."""
    
    def __init__(self, context: SessionContext):
        self.context = context
        self.state = SessionState.INITIALIZING
        self.handlers: Dict[SessionState, Callable] = {}
        self._register_handlers()
    
    def transition(self, event: str, data: Optional[Dict] = None) -> bool:
        """
        Trigger state transition.
        
        Returns: True if transition succeeded, False otherwise.
        """
        handler = self.handlers.get(self.state)
        if handler:
            next_state = handler(event, data)
            if next_state:
                self._save_state()
                self.state = next_state
                return True
        return False
    
    async def process_message(self, message: str) -> Optional[str]:
        """
        Process student message and return AI response.
        
        Orchestrates: validation → kernel execution → crisis check → 
        fidelity validation → storage → send.
        """
        pass
    
    async def emit_event(self, event: str, payload: Dict):
        """Emit event to frontend via WebSocket."""
        pass
    
    def _save_state(self):
        """Serialize current state to Redis + DB."""
        pass
    
    def _register_handlers(self):
        """Register state transition handlers."""
        pass
```

#### WebSocketManager
```python
class WebSocketManager:
    """Manage WebSocket connections per session."""
    
    def __init__(self):
        self.connections: Dict[str, WebSocket] = {}  # session_id -> WebSocket
    
    async def connect(self, session_id: str, websocket: WebSocket):
        """Register new WebSocket connection."""
        pass
    
    async def disconnect(self, session_id: str):
        """Cleanup connection + try resume if interrupted."""
        pass
    
    async def send(self, session_id: str, message: Dict) -> bool:
        """Send message to student via WebSocket. Returns success."""
        pass
    
    async def broadcast(self, session_id: str, event: str, payload: Dict):
        """Emit event to session (frontend)."""
        pass
```

---

## 5. FastAPI Routes

### WebSocket Endpoint
```python
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()
ws_manager = WebSocketManager()
fsm_registry: Dict[str, SessionFSM] = {}  # session_id -> FSM

@router.websocket("/ws/session/{session_id}")
async def websocket_session_endpoint(
    websocket: WebSocket,
    session_id: str
):
    """
    WebSocket endpoint for real-time session interaction.
    
    Flow:
    1. Accept WebSocket connection
    2. Create/restore SessionFSM
    3. Emit session_ready
    4. Listen for student messages
    5. Process with FSM
    6. Emit responses
    7. Handle disconnect gracefully
    """
    try:
        await websocket.accept()
        await ws_manager.connect(session_id, websocket)
        
        # Initialize FSM
        fsm = await initialize_session(session_id)
        fsm_registry[session_id] = fsm
        
        # Emit ready
        await fsm.emit_event("session_ready", {
            "session_id": session_id,
            "kernel": fsm.context.kernel_name
        })
        
        # Listen for messages
        while True:
            data = await websocket.receive_json()
            message = data.get("message", "").strip()
            
            if not message:
                await websocket.send_json({
                    "error": "Empty message"
                })
                continue
            
            # Process with FSM
            response = await fsm.process_message(message)
            
            # Send response to frontend
            if response:
                await ws_manager.send(session_id, {
                    "type": "ai_response",
                    "message": response,
                    "skills": fsm.context.metadata.get("skills", []),
                    "timestamp": datetime.utcnow().isoformat()
                })
    
    except WebSocketDisconnect:
        await ws_manager.disconnect(session_id)
    except Exception as e:
        fsm = fsm_registry.get(session_id)
        if fsm:
            await fsm.transition("error", {"error": str(e)})
        await websocket.close(code=1011)
```

### REST Endpoints
```python
# GET /api/sessions/{session_id}
async def get_session(session_id: str):
    """Retrieve session details + history."""
    pass

# POST /api/sessions
async def create_session(student_id: str, kernel: Optional[str] = None):
    """Create new session."""
    pass

# POST /api/sessions/{session_id}/end
async def end_session(session_id: str):
    """Gracefully end session."""
    pass

# GET /api/sessions/{session_id}/history
async def get_conversation_history(session_id: str, limit: int = 20):
    """Retrieve conversation history."""
    pass
```

---

## 6. Database Schema

### Sessions Table
```sql
CREATE TABLE sessions (
    id UUID PRIMARY KEY,
    student_id UUID NOT NULL REFERENCES students(id),
    kernel_name VARCHAR(50) NOT NULL,
    current_state VARCHAR(50) NOT NULL,
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ended_at TIMESTAMP NULL,
    total_turns INT DEFAULT 0,
    is_escalated BOOLEAN DEFAULT FALSE,
    escalation_reason VARCHAR(255) NULL,
    metadata JSONB DEFAULT '{}',
    INDEX (student_id),
    INDEX (started_at)
);

CREATE TABLE messages (
    id UUID PRIMARY KEY,
    session_id UUID NOT NULL REFERENCES sessions(id),
    turn_number INT NOT NULL,
    student_message TEXT NOT NULL,
    ai_response TEXT NOT NULL,
    kernel_name VARCHAR(50) NOT NULL,
    micro_skills JSONB DEFAULT '[]',
    behavioral_metrics JSONB DEFAULT '{}',
    fidelity_result JSONB DEFAULT '{}',
    crisis_level VARCHAR(20) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX (session_id),
    INDEX (created_at)
);
```

---

## 7. WebSocket Message Format

### Client → Server
```json
{
  "type": "message",
  "message": "I've been feeling anxious lately",
  "timestamp": "2026-08-09T16:54:18Z"
}
```

### Server → Client

**AI Response**:
```json
{
  "type": "ai_response",
  "message": "I understand anxiety can be challenging...",
  "skills": ["empathic_reflection", "open_ended_question"],
  "crisis_level": "low",
  "timestamp": "2026-08-09T16:54:20Z",
  "turn": 1
}
```

**Status Update**:
```json
{
  "type": "ai_thinking",
  "timestamp": "2026-08-09T16:54:18Z"
}
```

**Crisis Alert** (student sees safe version):
```json
{
  "type": "crisis_detected",
  "message": "I'm connecting you with a therapist who can help. Please hold.",
  "timestamp": "2026-08-09T16:54:25Z"
}
```

---

## 8. Implementation Plan

### Phase 2A: Core FSM Infrastructure
1. Define SessionState enum + transitions
2. Implement SessionContext data model
3. Build WebSocketManager
4. Create state handlers (dispatch logic)

### Phase 2B: Message Processing Pipeline
1. Implement message validation
2. Integrate EkolKernel execution
3. Add crisis detection
4. Build fidelity validation loop

### Phase 2C: Persistence & Recovery
1. Implement session state serialization (Redis)
2. Add message storage (PostgreSQL)
3. Build session recovery on reconnect
4. Implement timeout logic

### Phase 2D: WebSocket & Events
1. Implement WebSocket endpoint
2. Build event emission system
3. Create frontend-backend message contract
4. Add error handling + logging

### Phase 2E: Testing & Optimization
1. Unit tests for state transitions
2. Integration tests (FSM + kernel + DB)
3. Load testing (concurrent sessions)
4. Network resilience testing

---

## 9. Success Criteria

### Code Quality
- [ ] >85% test coverage
- [ ] All async operations properly handled
- [ ] Type hints complete (mypy --strict)
- [ ] Error handling comprehensive

### Functional
- [ ] Session initialization <2s
- [ ] Message processing <3s (kernel + LLM)
- [ ] Response delivery <500ms (WebSocket send)
- [ ] Crisis detection 100% accurate on test set
- [ ] Session recovery works after network drop
- [ ] Timeout works correctly

### Performance
- [ ] Supports 100+ concurrent sessions
- [ ] Latency <500ms p95 for response
- [ ] DB writes non-blocking
- [ ] Memory usage stable over 1hr sessions

### Safety
- [ ] Crisis detection: zero false negatives
- [ ] All state transitions logged
- [ ] Message audit trail complete
- [ ] No data loss on network failure

---

## 10. Dependencies

### External Libraries
- `fastapi` (WebSocket support)
- `python-socketio` (Socket.IO as fallback)
- `sqlalchemy` (database)
- `pydantic` (validation)
- `redis` (state cache)

### Internal
- `app.kernels` (EkolKernel + crisis detection)
- `app.models` (Session, Message, Student)
- `app.database` (PostgreSQL + Redis)

---

## 11. Risk Mitigation

### Risk: Network Failures
**Mitigation**: Message queue + reconnection logic + state recovery

### Risk: Concurrent Message Processing
**Mitigation**: Lock on session_id during processing; queue messages if processing

### Risk: Database Bottleneck
**Mitigation**: Async writes + Redis cache + index on session_id

### Risk: Kernel Timeout
**Mitigation**: Timeout with fallback response; retry once before failing

---

## 12. Phase 2 Deliverables

By end of Phase 2:
- [ ] SessionFSM fully implemented with 12 states
- [ ] WebSocket endpoint with real-time messaging
- [ ] Crisis detection + escalation working
- [ ] Message persistence + audit trail
- [ ] Network resilience + reconnection
- [ ] Session serialization for recovery
- [ ] >85% test coverage
- [ ] Ready for integration with frontend (Phase 3)

---

**Next Spec**: `/catalyze-spec "Micro-skill Labeling & Behavioral Metrics"`
