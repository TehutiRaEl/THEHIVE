import { useEffect, useState } from 'react';
import type { TabId } from '../../types';

interface NavItem {
  id: TabId | string;
  label: string;
  icon: string;
  wired: boolean; // false = shown honestly as not-yet-connected, not hidden
}

// The founder's sketch: Settings, Govern, Hive, Commune, Swarms, Arena, Tasks, Cloudflare Workers AI,
// Upload Files, Active Skills, Projects, Dream Logs, in exactly that order (Connectors and Training were
// removed, FE-013). Everything else the Command Center has lives under "More". Nothing is deleted.
const MAIN: NavItem[] = [
  { id: 'settings', label: 'Settings', icon: '⚙', wired: true },
  { id: 'govern', label: 'Govern', icon: '🏛', wired: true },
  { id: 'hive', label: 'Hive', icon: '🐝', wired: true },
  { id: 'commune', label: 'Commune', icon: '💬', wired: true },
  { id: 'swarms', label: 'Swarms', icon: '🧠', wired: true },
  { id: 'arena', label: 'Arena', icon: '⚔', wired: true },
  { id: 'missions', label: 'Tasks', icon: '✓', wired: true },
  { id: 'ml-status', label: 'Cloudflare Workers AI', icon: '☁', wired: true },
  { id: 'sources', label: 'Upload Files', icon: '📁', wired: true },
  { id: 'skills', label: 'Active Skills', icon: '⚡', wired: true },
  { id: 'world', label: 'Projects', icon: '📂', wired: true },
  { id: 'dream', label: 'Dream Logs', icon: '🌙', wired: true },
];

const MORE: NavItem[] = [
  { id: 'constitution', label: 'Constitution', icon: '📜', wired: true },
  { id: 'proposals', label: 'Proposals', icon: '📋', wired: true },
  { id: 'roadmap', label: 'Roadmap', icon: '🗺', wired: true },
  { id: 'updates', label: 'Updates', icon: '📣', wired: true },
  { id: 'grok-bridge', label: 'Grok Bridge', icon: '🌉', wired: true },
  { id: 'legal', label: 'Legal Learning', icon: '⚖', wired: true },
  { id: 'venture', label: 'Venture Planner', icon: '🚀', wired: true },
  { id: 'body', label: 'Body & Lineage', icon: '🧬', wired: true },
  { id: 'wow', label: 'Colonies', icon: '🌐', wired: true },
  { id: '4d', label: '4D Tesseract', icon: '🔲', wired: true },
  { id: 'arcane', label: 'Arcane Wiring', icon: '🔮', wired: true },
  { id: 'dreaming', label: 'The Hive Dreaming', icon: '🌌', wired: true },
];

interface LeftNavProps {
  activeSection: string | null;
  onSelect: (id: string) => void;
  // With text: send it to Kai El. Without: just open / focus the chat.
  onCommune: (text?: string) => void;
}

export default function LeftNav({ activeSection, onSelect, onCommune }: LeftNavProps) {
  const [commandValue, setCommandValue] = useState('');
  const [moreOpen, setMoreOpen] = useState(false);
  // Opening any entry that lives under "More" keeps that group open so the active item is visible.
  const activeInMore = MORE.some((m) => m.id === activeSection);
  useEffect(() => { if (activeInMore) setMoreOpen(true); }, [activeInMore]);

  const renderItem = (item: NavItem) => {
    const isActive = activeSection === item.id;
    const accessibleName = !item.wired
      ? `${item.label} (not yet connected)`
      : item.label;
    return (
      <button
        key={item.id}
        type="button"
        onClick={() => (item.id === 'commune' ? onCommune() : onSelect(item.id))}
        className={`w-full flex items-center gap-2.5 px-3 py-1.5 rounded-lg text-sm text-left transition-all
        ${isActive
          ? 'bg-yale/40 text-cyan-neon shadow-neon-cyan border border-cyan-glow/40'
          : 'text-slate-300 hover:bg-white/5 hover:text-cyan-glow border border-transparent'}
        ${!item.wired ? 'opacity-50' : ''}`}
        title={!item.wired ? `${item.label} — not yet connected` : item.label}
        aria-label={accessibleName}
        aria-current={isActive ? 'page' : undefined}
        aria-disabled={!item.wired ? true : undefined}
      >
        <span className="w-4 text-center" aria-hidden="true">{item.icon}</span>
        <span className="truncate">{item.label}</span>
        {!item.wired && <span className="ml-auto text-[9px] text-slate-500">soon</span>}
      </button>
    );
  };

  return (
    <nav
      aria-label="Kai EL OS primary navigation"
      className="w-56 shrink-0 h-full flex flex-col bg-void-900 border-r border-white/5 py-3 px-2 gap-0.5 font-body"
    >
      <div className="flex flex-col gap-0.5 flex-1 min-h-0 overflow-y-auto">
        <div className="flex flex-col gap-0.5" role="group" aria-label="Main sections">
          {MAIN.map(renderItem)}
        </div>
        <div className="h-px bg-white/10 mx-2 my-2" role="separator" />
        <button
          type="button"
          onClick={() => setMoreOpen((o) => !o)}
          aria-expanded={moreOpen}
          aria-controls="leftnav-more"
          className="w-full flex items-center gap-2.5 px-3 py-1.5 rounded-lg text-sm text-left text-slate-400 hover:bg-white/5 hover:text-cyan-glow border border-transparent"
        >
          <span className={`w-4 text-center transition-transform ${moreOpen ? 'rotate-0' : '-rotate-90'}`} aria-hidden="true">▾</span>
          <span>More</span>
          <span className="ml-auto text-[10px] text-slate-500">{MORE.length}</span>
        </button>
        {moreOpen && (
          <div id="leftnav-more" className="flex flex-col gap-0.5" role="group" aria-label="More sections">
            {MORE.map(renderItem)}
          </div>
        )}
      </div>
      <div className="mt-3 pt-3 border-t border-white/10">
        <div className="flex items-center gap-1 mb-2 px-1">
          <span className="text-cyan-glow text-xs" aria-hidden="true">✳</span>
          <span className="text-[10px] uppercase tracking-widest text-slate-500" id="leftnav-commands-label">
            Commands
          </span>
        </div>
        <input
          value={commandValue}
          onChange={(e) => setCommandValue(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Enter' && commandValue.trim()) {
              onCommune(commandValue.trim());
              setCommandValue('');
            }
          }}
          placeholder="Type a command for Kai El"
          aria-labelledby="leftnav-commands-label"
          aria-label="Command for Kai El — press Enter to send it"
          className="w-full bg-void-800 border border-white/10 rounded-lg px-3 py-2 text-xs text-slate-200 placeholder:text-slate-600 focus:outline-none focus:border-cyan-glow/50"
        />
      </div>
    </nav>
  );
}
