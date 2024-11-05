export type EinVerdict = "NEURAL" | "SYNC" | "ACTIVE" | "IDLE" | "DRIFT" | "VOID";
export type NeuralStage = "neural" | "syncing" | "processing" | "dormant";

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

export const VERDICT_COLOR: Record<EinVerdict, string> = {
  NEURAL:  "#00ff41",
  SYNC:    "#39ff14",
  ACTIVE:  "#7fff00",
  IDLE:    "#d4ff00",
  DRIFT:   "#ff6600",
  VOID:    "#3d3d3d",
};

export const VERDICT_SYMBOL: Record<EinVerdict, string> = {
  NEURAL:  "◉",
  SYNC:    "◎",
  ACTIVE:  "○",
  IDLE:    "◌",
  DRIFT:   "·",
  VOID:    "×",
};

export const STAGE_LABEL: Record<NeuralStage, string> = {
  neural:     "[ NEURAL ]",
  syncing:    "[ SYNCING ]",
  processing: "[ PROCESSING ]",
  dormant:    "[ DORMANT ]",
};
