import { createSlice, PayloadAction } from '@reduxjs/toolkit'

interface AnalysisCard {
  title: string
  finding: string
  recommendation: string
  metadata?: Record<string, any>
}

interface Analysis {
  sessionId: string
  cards: AnalysisCard[]
  generatedAt: number
  metrics: {
    avgLatency: number
    questionDistribution: Record<string, number>
    microSkillTags: string[]
    reflectionDepth: number
  }
}

interface AnalysisState {
  analyses: Record<string, Analysis>
  isLoading: boolean
  error: string | null
}

const initialState: AnalysisState = {
  analyses: {},
  isLoading: false,
  error: null,
}

const analysisSlice = createSlice({
  name: 'analysis',
  initialState,
  reducers: {
    fetchAnalysisStart: (state) => {
      state.isLoading = true
    },
    fetchAnalysisSuccess: (state, action: PayloadAction<Analysis>) => {
      state.isLoading = false
      state.analyses[action.payload.sessionId] = action.payload
    },
    fetchAnalysisFailure: (state, action: PayloadAction<string>) => {
      state.isLoading = false
      state.error = action.payload
    },
    clearAnalysis: (state, action: PayloadAction<string>) => {
      delete state.analyses[action.payload]
    },
  },
})

export const {
  fetchAnalysisStart,
  fetchAnalysisSuccess,
  fetchAnalysisFailure,
  clearAnalysis,
} = analysisSlice.actions
export type { AnalysisState }
export default analysisSlice.reducer
