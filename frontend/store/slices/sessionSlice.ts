import { createSlice, PayloadAction } from '@reduxjs/toolkit'

interface Transcript {
  speaker: 'therapist' | 'student'
  text: string
  timestamp: number
}

interface Session {
  id: string
  ekol: 'bdt' | 'psychodynamic' | 'humanistic' | 'systemic' | 'emdr'
  patientId: string
  status: 'lobby' | 'active' | 'paused' | 'completed'
  transcript: Transcript[]
  startTime?: number
  endTime?: number
}

interface SessionState {
  currentSession: Session | null
  sessions: Session[]
  isLoading: boolean
  error: string | null
}

const initialState: SessionState = {
  currentSession: null,
  sessions: [],
  isLoading: false,
  error: null,
}

const sessionSlice = createSlice({
  name: 'session',
  initialState,
  reducers: {
    startSessionStart: (state) => {
      state.isLoading = true
    },
    startSessionSuccess: (state, action: PayloadAction<Session>) => {
      state.isLoading = false
      state.currentSession = action.payload
    },
    startSessionFailure: (state, action: PayloadAction<string>) => {
      state.isLoading = false
      state.error = action.payload
    },
    addTranscript: (state, action: PayloadAction<Transcript>) => {
      if (state.currentSession) {
        state.currentSession.transcript.push(action.payload)
      }
    },
    updateSessionStatus: (state, action: PayloadAction<Session['status']>) => {
      if (state.currentSession) {
        state.currentSession.status = action.payload
      }
    },
    endSession: (state) => {
      if (state.currentSession) {
        state.currentSession.status = 'completed'
        state.currentSession.endTime = Date.now()
        state.sessions.push(state.currentSession)
        state.currentSession = null
      }
    },
  },
})

export const {
  startSessionStart,
  startSessionSuccess,
  startSessionFailure,
  addTranscript,
  updateSessionStatus,
  endSession,
} = sessionSlice.actions
export type { SessionState }
export default sessionSlice.reducer
