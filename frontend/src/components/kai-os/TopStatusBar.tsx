import type { HiveData } from '../../hooks/useHiveData';
import { computeBindings } from '../../utils/readiness';
import { useLatency } from '../../hooks/useLatency';
import ThemeToggle from './ThemeToggle';

// Thematic constant, not a computed metric (FE-004): Kai's tone. It is labelled "not measured"
// on screen so it is never mistaken for a reading.
const KAI_FREQUENCY_HZ = 432;

interface TopStatusBarProps {
  hive: HiveData;
  onOpenBiosystem?: () => void;
  onOpenGatewayConsole?: () => void;
  // The phone layout has its own switch in its header; the desktop bar shows this one.
  showThemeToggle?: boolean;
}

export default function TopStatusBar({ hive, onOpenBiosystem, onOpenGatewayConsole, showThemeToggle = true }: TopStatusBarProps) {
  const latencyMs = useLatency();

  const topElo = hive.eloBoard[0]?.rating;
  const connectionLabel = hive.online ? 'Hive connection live' : 'Hive connection offline';
  const bindings = computeBindings(hive.debugEnv);

  return (
    <header
      role="banner"
      aria-label="Hive status bar"
      className="relative flex items-center gap-6 px-5 h-11 bg-void-900/80 backdrop-blur-xs text-xs font-body overflow-x-auto whitespace-nowrap [mask-image:linear-gradient(to_right,#000_92%,transparent)] sm:[mask-image:none]"
    >
      {/* neon underline — the live wire under the status bar */}
      <div className="absolute bottom-0 left-0 right-0 h-px pointer-events-none" aria-hidden="true"
        style={{ background: 'linear-gradient(90deg, transparent, rgba(0,229,255,0.55) 20%, rgba(139,92,246,0.55) 60%, rgba(255,209,102,0.4) 85%, transparent)' }} />
      <span
        className="flex items-center gap-1.5 font-display tracking-wider"
        role="status"
        aria-live="polite"
        aria-label={connectionLabel}
      >
        <span
          className={`h-1.5 w-1.5 rounded-full ${hive.online ? 'bg-emerald-400 animate-pulse shadow-neon-cyan' : 'bg-slate-600'}`}
          aria-hidden="true"
        />
        <span className={hive.online ? 'text-emerald-300' : 'text-slate-500'} style={hive.online ? { textShadow: '0 0 10px rgba(52,211,153,0.7)' } : undefined}>
          {hive.online ? 'LIVE' : 'OFFLINE'}
        </span>
      </span>
      <span className="text-slate-600" aria-hidden="true">|</span>
      <span className="text-slate-400">
        ELO <span className="text-cyan-neon font-semibold" style={{ textShadow: '0 0 10px rgba(0,229,255,0.5)' }}>{topElo != null ? Math.round(topElo) : '—'}</span>
      </span>
      <span className="text-violet-bright" style={{ textShadow: '0 0 10px rgba(139,92,246,0.5)' }} aria-label={`${KAI_FREQUENCY_HZ} hertz, Kai's tone, not measured`}>
        {KAI_FREQUENCY_HZ} Hz <span className="text-slate-500 text-[10px]">· Kai&apos;s tone (not measured)</span>
      </span>
      <span className="text-slate-400">
        Hive <span className="text-slate-100">{hive.agents.length} agents</span>
      </span>
      <span className="text-slate-400">
        Models <span className="text-slate-100">{hive.llm?.active_provider ?? (hive.aiBound ? 'bound' : 'unavailable')}</span>
      </span>
      <span
        className="text-slate-400"
        title={bindings.degraded
          ? 'No data: /v11/debug/env did not answer'
          : 'Read live from /v11/debug/env (names only): ' + bindings.checks.map((c) => `${c.bound ? '✓' : '✗'} ${c.label}`).join(', ')}
      >
        Bindings{' '}
        <span className="text-gold-neon font-semibold" style={{ textShadow: '0 0 10px rgba(232,193,90,0.5)' }}>
          {bindings.bound != null ? `${bindings.bound}/${bindings.total}` : 'no data'}
        </span>
      </span>
      {onOpenBiosystem && (
        <button
          type="button"
          onClick={onOpenBiosystem}
          className="ml-auto px-2 py-0.5 rounded border border-violet-bright/30 text-violet-bright hover:bg-violet-bright/10 hover:border-violet-bright/60 shrink-0"
          style={{ textShadow: '0 0 8px rgba(139,92,246,0.5)' }}
          title="Open the Biosystem Architecture dashboard"
          aria-label="Open Biosystem Architecture dashboard"
        >
          <span aria-hidden="true">🧬 </span>Biosystem
        </button>
      )}
      {onOpenGatewayConsole && (
        <button
          type="button"
          onClick={onOpenGatewayConsole}
          className={`${onOpenBiosystem ? '' : 'ml-auto '}px-2 py-0.5 rounded border border-cyan-neon/30 text-cyan-neon hover:bg-cyan-neon/10 hover:border-cyan-neon/60 shrink-0`}
          style={{ textShadow: '0 0 8px rgba(0,229,255,0.5)' }}
          title="Open the Gateway Console (BYO LLM keys + live research tools)"
          aria-label="Open Gateway Console"
        >
          <span aria-hidden="true">⬡ </span>Gateway
        </button>
      )}
      {showThemeToggle && <span className={onOpenBiosystem || onOpenGatewayConsole ? 'shrink-0' : 'ml-auto shrink-0'}><ThemeToggle /></span>}
      <span className="text-slate-500">
        Latency <span className="text-emerald-300">{latencyMs != null ? `${latencyMs}ms` : '—'}</span>
      </span>
    </header>
  );
}
