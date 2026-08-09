import { configureStore } from '@reduxjs/toolkit'
import userReducer, { UserState } from './slices/userSlice'
import sessionReducer, { SessionState } from './slices/sessionSlice'
import analysisReducer, { AnalysisState } from './slices/analysisSlice'

export const store = configureStore({
  reducer: {
    user: userReducer,
    session: sessionReducer,
    analysis: analysisReducer,
  },
})

export type RootState = {
  user: UserState
  session: SessionState
  analysis: AnalysisState
}
export type AppDispatch = typeof store.dispatch

// Re-export state types for components
export type { UserState, SessionState, AnalysisState }
