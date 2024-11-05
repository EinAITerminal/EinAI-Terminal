<template>
  <div class="agent-card" :style="{ borderColor: verdictColor }">
    <div class="card-header">
      <div class="agent-info">
        <span class="symbol" :style="{ color: verdictColor }">{{ verdictSym }}</span>
        <div class="agent-names">
          <span class="agent-id">{{ report.agent_id }}</span>
          <span class="stage">{{ stageLabel }}</span>
        </div>
      </div>
      <div class="verdict" :style="{ color: verdictColor }">{{ report.verdict }}</div>
    </div>

    <div class="score-block">
      <span class="score-num" :style="{ color: verdictColor }">{{ report.ein_score.toFixed(1) }}</span>
      <span class="score-label">EIN SCORE</span>
    </div>

    <div class="bar-track">
      <div class="bar-fill" :style="{ width: report.ein_score + '%', background: verdictColor }" />
    </div>

    <div class="metrics">
      <div class="metric" v-for="[k, v] in metricEntries" :key="k">
        <span class="m-key">{{ fmtKey(k) }}</span>
        <span class="m-bar">
          <span class="m-fill" :style="{ width: v + '%', background: verdictColor + '66' }" />
        </span>
        <span class="m-val">{{ v.toFixed(0) }}</span>
      </div>
    </div>

    <div class="patterns" v-if="report.patterns.length">
      <span class="pattern-chip" v-for="p in report.patterns" :key="p"
            :style="{ borderColor: verdictColor + '55', color: verdictColor }">
        {{ p }}
      </span>
    </div>

    <div class="footer">
      <span class="addr">{{ shortAddr }}</span>
      <span class="time">{{ timeAgo }}</span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue";
import type { AgentReport } from "./types";
import { VERDICT_COLOR, VERDICT_SYMBOL, STAGE_LABEL } from "./types";

const props = defineProps<{ report: AgentReport }>();

const verdictColor = computed(() => VERDICT_COLOR[props.report.verdict]);
const verdictSym   = computed(() => VERDICT_SYMBOL[props.report.verdict]);
const stageLabel   = computed(() => STAGE_LABEL[props.report.neural_stage]);

const shortAddr = computed(() => {
  const a = props.report.wallet_address;
  return a.length > 14 ? a.slice(0, 6) + "…" + a.slice(-4) : a;
});

const metricEntries = computed(() =>
  Object.entries(props.report.metrics) as [string, number][]
);

const timeAgo = computed(() => {
  const d = Date.now() / 1000 - props.report.timestamp;
  if (d < 60)   return `${Math.floor(d)}s`;
  if (d < 3600) return `${Math.floor(d / 60)}m`;
  return `${Math.floor(d / 3600)}h`;
});

function fmtKey(k: string) {
  return k.replace(/_/g, " ").padEnd(14);
}
</script>

<style scoped>
.agent-card {
  background: #050a05;
  border: 1px solid #00ff41;
  border-radius: 4px;
  padding: 16px 18px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  font-family: 'JetBrains Mono', monospace;
  transition: box-shadow 0.2s;
}
.agent-card:hover {
  box-shadow: 0 0 20px rgba(0,255,65,0.12);
}
.card-header { display: flex; justify-content: space-between; align-items: flex-start; }
.agent-info  { display: flex; gap: 10px; align-items: center; }
.symbol      { font-size: 1.6rem; line-height: 1; }
.agent-names { display: flex; flex-direction: column; gap: 2px; }
.agent-id    { font-size: 0.9rem; font-weight: 700; color: #c8ffc8; }
.stage       { font-size: 0.62rem; color: #3d6b3d; letter-spacing: 0.1em; }
.verdict     { font-size: 0.75rem; font-weight: 700; letter-spacing: 0.15em; }

.score-block { display: flex; align-items: baseline; gap: 8px; }
.score-num   { font-size: 2.2rem; font-weight: 700; line-height: 1; }
.score-label { font-size: 0.6rem; color: #3d6b3d; letter-spacing: 0.12em; }

.bar-track {
  height: 2px;
  background: #0d1a0d;
  border-radius: 1px;
  overflow: hidden;
}
.bar-fill { height: 100%; transition: width 0.4s ease; }

.metrics { display: flex; flex-direction: column; gap: 4px; }
.metric  { display: flex; align-items: center; gap: 6px; font-size: 0.65rem; }
.m-key   { color: #3d6b3d; min-width: 108px; white-space: pre; }
.m-bar   { flex: 1; height: 3px; background: #0d1a0d; border-radius: 1px; overflow: hidden; }
.m-fill  { height: 100%; border-radius: 1px; }
.m-val   { color: #8fff8f; min-width: 28px; text-align: right; }

.patterns { display: flex; flex-wrap: wrap; gap: 4px; }
.pattern-chip {
  font-size: 0.58rem;
  border: 1px solid;
  padding: 1px 7px;
  border-radius: 2px;
  letter-spacing: 0.06em;
}
.footer {
  display: flex;
  justify-content: space-between;
  font-size: 0.6rem;
  color: #1a3d1a;
  padding-top: 4px;
  border-top: 1px solid #0d1a0d;
}
</style>
