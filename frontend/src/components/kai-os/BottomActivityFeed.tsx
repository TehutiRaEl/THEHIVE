import type { HiveData } from '../../hooks/useHiveData';
import { useLatency } from '../../hooks/useLatency';

interface BottomActivityFeedProps {
  hive: HiveData;
}

// "You literally watch Kai think": the bottom bar keeps only tiles with an honest source (FE-005):
// the agent count and the measured round-trip time, then the most recent heartbeat detail or a
// pending arena proposition, verbatim. The old Jobs / Goals / Plans tiles were removed: "Jobs"
// read a table nothing writes, and "Goals" and "Plans" were page sizes of other lists under
// the wrong names.
export default function BottomActivityFeed({ hive }: BottomActivityFeedProps) {
  const latencyMs = useLatency();
  const pendingChallenges = hive.challenges.filter(c => c.status === 'pending');
  const lastPulse = hive.pulse[0]?.detail;
  const thinking = pendingChallenges[0]?.proposition || lastPulse || (hive.online ? 'Awaiting the next heartbeat…' : 'Disconnected from the hive.');

  const columns = [
    { label: 'Agents', value: hive.online ? String(hive.agents.length) : 'no data', color: 'text-cyan-glow' },
    { label: 'Latency', value: latencyMs != null ? `${latencyMs} ms` : 'no data', color: 'text-emerald-400' },
    { label: 'Thinking / Demands', value: thinking, color: 'text-slate-200', wide: true },
  ];

  return (
    <div className="flex flex-wrap sm:flex-nowrap items-stretch gap-x-4 gap-y-1 px-4 py-2 bg-void-900/95 border-t border-white/5 text-[11px] font-body overflow-hidden">
      {columns.map((c) => (
        <div key={c.label} className={`flex flex-col justify-center ${c.wide ? 'flex-1 min-w-[8rem] sm:min-w-0' : 'shrink-0 w-28'}`}>
          <span className="text-slate-500 uppercase tracking-wider text-[9px] whitespace-nowrap">{c.label}</span>
          <span className={`${c.color} truncate`} title={typeof c.value === 'string' ? c.value : undefined}>
            {c.value}
          </span>
        </div>
      ))}
      <div className="w-full sm:w-auto sm:ml-auto flex items-center gap-2 shrink-0 text-slate-500">
        <span className={`h-1.5 w-1.5 rounded-full ${hive.online ? 'bg-emerald-400' : 'bg-red-500'}`} />
        {hive.online ? 'All systems operational' : 'Degraded — see Debugger'}
      </div>
    </div>
  );
}
