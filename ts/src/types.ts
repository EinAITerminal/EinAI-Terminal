export type EinVerdict = "NEURAL" | "SYNC" | "ACTIVE" | "IDLE" | "DRIFT" | "VOID";
export type NeuralStage = "neural" | "syncing" | "processing" | "dormant";

export interface AgentSignal {
  wallet_address: string;
  agent_id: string;
  tx_count_24h: number;
  unique_interactions: number;
  compute_units_used: number;
  program_calls: number;
  success_rate: number;
  avg_tx_fee_sol: number;
  pnl_24h_sol: number;
  instruction_diversity: number;
  token_programs_used: number;
  cross_program_invocations: number;
}

export interface NeuralMetrics {
  neural_score: number;
  behavior_index: number;
  efficiency_rating: number;
  pattern_coherence: number;
  threat_signal: number;
}

export interface AgentReport {
  report_id: string;
  wallet_address: string;
  agent_id: string;
  verdict: EinVerdict;
  ein_score: number;
  neural_stage: NeuralStage;
  metrics: NeuralMetrics;
  patterns: string[];
  timestamp: number;
}

export const VERDICT_SYMBOL: Record<EinVerdict, string> = {
  NEURAL:  "◉",
  SYNC:    "◎",
  ACTIVE:  "○",
  IDLE:    "◌",
  DRIFT:   "·",
  VOID:    "×",
};
