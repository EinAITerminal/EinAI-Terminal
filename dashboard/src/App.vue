<template>
  <div class="terminal">
    <header class="topbar">
      <div class="brand">
        <span class="brand-cursor">▌</span>
        <span class="brand-name">EinAI Terminal</span>
        <span class="brand-sub">// autonomous agent monitor</span>
      </div>
      <div class="top-stats">
        <span class="stat">AGENTS <b>{{ reports.length }}</b></span>
        <span class="stat" style="color:#00ff41">NEURAL <b>{{ neuralCount }}</b></span>
        <span class="stat" style="color:#3d3d3d">VOID <b>{{ voidCount }}</b></span>
        <span class="stat-time">{{ now }}</span>
      </div>
    </header>

    <div class="toolbar">
      <input v-model="search" class="t-input" placeholder="> search wallet or agent_id" />
      <select v-model="filterV" class="t-select">
        <option value="">-- all verdicts</option>
        <option v-for="v in verdicts" :key="v" :value="v">{{ v }}</option>
      </select>
      <select v-model="sortBy" class="t-select">
        <option value="score">sort: score</option>
        <option value="time">sort: recent</option>
      </select>
    </div>

    <div class="grid" v-if="filtered.length">
      <AgentCard v-for="r in filtered" :key="r.report_id" :report="r" />
    </div>
    <div class="empty" v-else>
      <p>// no agents match filter</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from "vue";
import AgentCard from "./AgentCard.vue";
import type { AgentReport, EinVerdict } from "./types";

const verdicts: EinVerdict[] = ["NEURAL", "SYNC", "ACTIVE", "IDLE", "DRIFT", "VOID"];
const search  = ref("");
const filterV = ref<EinVerdict | "">("");
const sortBy  = ref<"score" | "time">("score");
const now     = ref(new Date().toISOString().slice(11, 19));

let ticker: ReturnType<typeof setInterval>;
onMounted(() => { ticker = setInterval(() => { now.value = new Date().toISOString().slice(11, 19); }, 1000); });
onUnmounted(() => clearInterval(ticker));

const reports = ref<AgentReport[]>([
  {
    report_id: "EINAI001",
    wallet_address: "NeuralAgent1111111111111111111111111111pump",
    agent_id: "ein-alpha",
    verdict: "NEURAL",
    ein_score: 94.2,
    neural_stage: "neural",
    metrics: { neural_score: 100, behavior_index: 92, efficiency_rating: 88, pattern_coherence: 95, threat_signal: 98 },
    patterns: ["high_activity", "broad_reach", "compute_heavy", "high_success", "profitable", "cross_program"],
    timestamp: Date.now() / 1000 - 90,
  },
  {
    report_id: "EINAI002",
    wallet_address: "SyncAgent222222222222222222222222222222pump",
    agent_id: "ein-beta",
    verdict: "SYNC",
    ein_score: 77.5,
    neural_stage: "syncing",
    metrics: { neural_score: 80, behavior_index: 75, efficiency_rating: 72, pattern_coherence: 78, threat_signal: 85 },
    patterns: ["high_activity", "high_success", "low_fee", "profitable"],
    timestamp: Date.now() / 1000 - 480,
  },
  {
    report_id: "EINAI003",
    wallet_address: "DriftAgent333333333333333333333333333pump",
    agent_id: "ein-gamma",
    verdict: "DRIFT",
    ein_score: 24.1,
    neural_stage: "dormant",
    metrics: { neural_score: 20, behavior_index: 18, efficiency_rating: 30, pattern_coherence: 25, threat_signal: 40 },
    patterns: ["low_fee"],
    timestamp: Date.now() / 1000 - 7200,
  },
]);

const filtered = computed(() => {
  let r = reports.value;
  if (search.value) {
    const q = search.value.toLowerCase();
    r = r.filter(x => x.agent_id.toLowerCase().includes(q) || x.wallet_address.toLowerCase().includes(q));
  }
  if (filterV.value) r = r.filter(x => x.verdict === filterV.value);
  return [...r].sort((a, b) =>
    sortBy.value === "score" ? b.ein_score - a.ein_score : b.timestamp - a.timestamp
  );
});

const neuralCount = computed(() => reports.value.filter(r => r.verdict === "NEURAL").length);
const voidCount   = computed(() => reports.value.filter(r => r.verdict === "VOID").length);
</script>

<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  background: #000;
  color: #00ff41;
  font-family: 'JetBrains Mono', monospace;
  min-height: 100vh;
}
.terminal { max-width: 1280px; margin: 0 auto; padding: 20px 16px; }

.topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 12px;
  border-bottom: 1px solid #0d2b0d;
  margin-bottom: 16px;
}
.brand { display: flex; align-items: center; gap: 8px; }
.brand-cursor {
  color: #00ff41;
  animation: blink 1s step-start infinite;
  font-size: 1.4rem;
}
@keyframes blink { 50% { opacity: 0; } }
.brand-name { font-size: 1.1rem; font-weight: 700; color: #00ff41; letter-spacing: 0.08em; }
.brand-sub  { font-size: 0.65rem; color: #1a4d1a; }

.top-stats { display: flex; gap: 20px; align-items: center; font-size: 0.68rem; }
.stat { color: #1a4d1a; }
.stat b { color: #8fff8f; margin-left: 4px; }
.stat-time { color: #0d2b0d; font-size: 0.6rem; }

.toolbar { display: flex; gap: 8px; margin-bottom: 16px; flex-wrap: wrap; }
.t-input, .t-select {
  background: #000;
  border: 1px solid #0d2b0d;
  color: #00ff41;
  padding: 7px 12px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.75rem;
  outline: none;
  border-radius: 2px;
}
.t-input { flex: 1; min-width: 200px; }
.t-input::placeholder { color: #1a4d1a; }
.t-input:focus, .t-select:focus { border-color: #00ff41; }

.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
  gap: 12px;
}
.empty {
  text-align: center;
  padding: 80px 0;
  color: #1a4d1a;
  font-size: 0.85rem;
}
</style>
