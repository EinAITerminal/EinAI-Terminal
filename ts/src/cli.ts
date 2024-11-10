import type { AgentSignal, AgentReport, EinVerdict } from "./types";
import { VERDICT_SYMBOL } from "./types";

const VERDICT_COLOR: Record<EinVerdict, string> = {
  NEURAL:  "\x1b[38;5;82m",
  SYNC:    "\x1b[38;5;46m",
  ACTIVE:  "\x1b[38;5;118m",
  IDLE:    "\x1b[38;5;226m",
  DRIFT:   "\x1b[38;5;208m",
  VOID:    "\x1b[38;5;240m",
};
const RESET = "\x1b[0m";
const DIM   = "\x1b[2m";
const BOLD  = "\x1b[1m";

function scoreBar(score: number, width = 30): string {
  const filled = Math.round((score / 100) * width);
  return "█".repeat(filled) + "░".repeat(width - filled);
}

function formatScore(score: number, verdict: EinVerdict): string {
  const c = VERDICT_COLOR[verdict];
  return `${c}${BOLD}${score.toFixed(1)}${RESET}`;
}

function printReport(r: AgentReport): void {
  const c = VERDICT_COLOR[r.verdict];
  const sym = VERDICT_SYMBOL[r.verdict];

  console.log(`\n${DIM}${"─".repeat(52)}${RESET}`);
  console.log(`${c}${BOLD} ${sym} ${r.verdict.padEnd(8)}${RESET}  ${BOLD}${r.agent_id}${RESET}`);
  console.log(`${DIM}  ${r.wallet_address.slice(0, 20)}…${RESET}`);
  console.log(`\n  EIN SCORE  ${formatScore(r.ein_score, r.verdict)}`);
  console.log(`  ${c}${scoreBar(r.ein_score)}${RESET}  ${r.neural_stage.toUpperCase()}`);
  console.log(`\n${DIM}  ─ Metrics ─────────────────────────${RESET}`);
  console.log(`  Neural     ${r.metrics.neural_score.toFixed(0).padStart(3)}`);
  console.log(`  Behavior   ${r.metrics.behavior_index.toFixed(0).padStart(3)}`);
  console.log(`  Efficiency ${r.metrics.efficiency_rating.toFixed(0).padStart(3)}`);
  console.log(`  Coherence  ${r.metrics.pattern_coherence.toFixed(0).padStart(3)}`);
  console.log(`  Threat     ${r.metrics.threat_signal.toFixed(0).padStart(3)}`);

  if (r.patterns.length > 0) {
    console.log(`\n${DIM}  ─ Patterns ─────────────────────────${RESET}`);
    r.patterns.forEach(p => console.log(`  ${c}✓${RESET} ${p}`));
  }
  console.log(`${DIM}${"─".repeat(52)}${RESET}\n`);
}

function mockReport(wallet: string, agentId: string): AgentReport {
  const score = 55 + Math.random() * 40;
  const verdict: EinVerdict = score >= 90 ? "NEURAL"
    : score >= 75 ? "SYNC"
    : score >= 60 ? "ACTIVE"
    : score >= 40 ? "IDLE"
    : score >= 20 ? "DRIFT" : "VOID";

  return {
    report_id:     wallet.slice(0, 8).toUpperCase(),
    wallet_address: wallet,
    agent_id:       agentId,
    verdict,
    ein_score:      parseFloat(score.toFixed(2)),
    neural_stage:   score >= 75 ? "neural" : score >= 50 ? "syncing" : "processing",
    metrics: {
      neural_score:      parseFloat((score * 0.9 + Math.random() * 10).toFixed(2)),
      behavior_index:    parseFloat((score * 0.85 + Math.random() * 15).toFixed(2)),
      efficiency_rating: parseFloat((score * 0.95 + Math.random() * 5).toFixed(2)),
      pattern_coherence: parseFloat((score * 0.8 + Math.random() * 20).toFixed(2)),
      threat_signal:     parseFloat((80 + Math.random() * 20).toFixed(2)),
    },
    patterns: score >= 70 ? ["high_activity", "broad_reach", "high_success"] : ["profitable"],
    timestamp: Date.now() / 1000,
  };
}

function main(): void {
  const args = process.argv.slice(2);

  if (args.includes("--help") || args.length === 0) {
    console.log(`
${BOLD}EinAI Terminal CLI${RESET}
${DIM}Autonomous AI agent on-chain behavior analysis${RESET}

Usage:
  npx ts-node src/cli.ts --wallet <address> [--agent <id>]
  npx ts-node src/cli.ts --demo
  npx ts-node src/cli.ts --batch

Options:
  --wallet <addr>   Wallet address to analyze
  --agent  <id>     Agent identifier (default: auto)
  --demo            Run demo analysis
  --batch           Analyze 3 sample agents
`);
    return;
  }

  if (args.includes("--batch")) {
    console.log(`\n${BOLD}EinAI Terminal — Batch Scan${RESET} ${DIM}(3 agents)${RESET}`);
    const agents = [
      { wallet: "NeuralAgent1111111111111111111111111111pump", id: "ein-batch-001" },
      { wallet: "SyncAgent22222222222222222222222222222pump",  id: "ein-batch-002" },
      { wallet: "DriftAgent3333333333333333333333333333pump", id: "ein-batch-003" },
    ];
    agents.forEach(a => printReport(mockReport(a.wallet, a.id)));
    return;
  }

  const walletIdx = args.indexOf("--wallet");
  const agentIdx  = args.indexOf("--agent");
  const wallet = walletIdx !== -1 ? args[walletIdx + 1] : "DemoWalletXXXXXXXXXXXXXXXXXXXXXXXXXXpump";
  const agentId = agentIdx !== -1 ? args[agentIdx + 1] : `ein-${wallet.slice(0, 6).toLowerCase()}`;

  console.log(`\n${BOLD}EinAI Terminal${RESET} ${DIM}— analyzing agent…${RESET}`);
  printReport(mockReport(wallet, agentId));
}

main();
