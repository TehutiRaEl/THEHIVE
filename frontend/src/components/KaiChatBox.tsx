/**
 * KaiChatBox.tsx — Commune with Kai El.
 * Real chat: POSTs to the edge Queen's /v11/command_text (Workers AI persona),
 * with graceful offline handling. All keyboard input works uninterrupted.
 */
import { useState, useRef, useEffect } from 'react';
import FounderKeyBox from './FounderKeyBox';
import { founderAuthHeader, getFounderKey, useFounderKey } from '../utils/founderKey';
import { API_BASE_URL } from '../utils/constants';
import { useHiveData } from '../hooks/useHiveData';

interface ChatMessage {
  id: string;
  sender: 'user' | 'kai' | 'error';
  content: string;
  timestamp: Date;
}

const KaiChatBox = () => {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [loading, setLoading] = useState(false);
  // Minimized by default — this box used to sit permanently over whatever the
  // tab was showing (e.g. the Arena's live challenge list). Now it's a small
  // pill until clicked, and collapses back down on close.
  const [minimized, setMinimized] = useState(true);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const [refused, setRefused] = useState(false);
  const founderKey = useFounderKey();
  // A newly saved key gets a fresh chance: forget the last refusal.
  useEffect(() => { setRefused(false); }, [founderKey]);
  // "Founder" once FOUNDER_KEY is bound, "YOU" until then (task 35, 2026-08-04 request).
  // debugEnv.secrets_present.includes('FOUNDER_KEY') is only correct as of the same
  // firing that added FOUNDER_KEY to worker/src/index.js's expectedSecrets list — see
  // that commit for the bug this was silently hitting beforehand.
  const { debugEnv } = useHiveData();
  const founderBound = !!debugEnv?.secrets_present.includes('FOUNDER_KEY');

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const send = async (cmd: string) => {
    if (!cmd.trim() || loading) return;
    // Commune is founder-only: without a key there is nothing to send (see utils/founderKey.ts).
    if (!getFounderKey()) {
      setMessages(prev => [...prev, { id: Date.now() + 'e', sender: 'error', content: 'Commune with Kai El is founder-only. Enter the founder key above to unlock it on this device.', timestamp: new Date() }]);
      return;
    }
    // Sent back with the request so Kai El has real short-term memory of the
    // conversation — /v11/command_text is otherwise stateless per call.
    const history = messages
      .filter((m) => m.sender === 'user' || m.sender === 'kai')
      .slice(-6)
      .map((m) => ({ sender: m.sender, content: m.content }));
    setMessages(prev => [...prev, { id: Date.now() + 'u', sender: 'user', content: cmd, timestamp: new Date() }]);
    setInputValue('');
    setLoading(true);
    try {
      const res = await fetch(`${API_BASE_URL}/v11/command_text`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', ...founderAuthHeader() },
        body: JSON.stringify({ command: cmd, history }),
        signal: AbortSignal.timeout(30000),
      });
      if (res.status === 401) {
        setRefused(true);
        setMessages(prev => [...prev, { id: Date.now() + 'e', sender: 'error', content: 'The Hive refused the founder key, so Kai El did not answer. Check the key and save it again.', timestamp: new Date() }]);
        return;
      }
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      setRefused(false);
      const data = await res.json();
      setMessages(prev => [...prev, { id: Date.now() + 'k', sender: 'kai', content: data.result || 'No response.', timestamp: new Date() }]);
    } catch (e) {
      setMessages(prev => [...prev, {
        id: Date.now() + 'e', sender: 'error',
        content: 'Kai El is unreachable from here (' + (e as Error).message + '). The chat speaks to the live Queen — open the deployed portal to commune.',
        timestamp: new Date(),
      }]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter' && inputValue.trim()) send(inputValue.trim());
  };

  const colorFor = (s: ChatMessage['sender']) => s === 'user' ? '#88ccff' : s === 'kai' ? '#a0e8ff' : '#ff8888';

  if (minimized) {
    return (
      <button
        onClick={() => setMinimized(false)}
        style={{
          position: 'fixed', bottom: 20, left: 20, zIndex: 50,
          display: 'flex', alignItems: 'center', gap: 8,
          background: 'rgba(0, 0, 0, 0.8)', borderRadius: 999, padding: '10px 16px',
          color: '#00e8ff', fontFamily: 'monospace', fontSize: 11, letterSpacing: '.1em',
          border: '1px solid rgba(0,200,255,0.25)', cursor: 'pointer',
        }}
        title="Open Commune with Kai El"
      >
        🌌 COMMUNE {messages.length > 0 && <span style={{ color: '#8b96b8' }}>({messages.length})</span>}
      </button>
    );
  }

  return (
    <div style={{
      position: 'fixed', bottom: 20, left: 20, width: 400, height: 500, maxWidth: 'calc(100vw - 40px)',
      background: 'rgba(0, 0, 0, 0.9)', borderRadius: 8, padding: 16,
      color: 'white', fontFamily: 'monospace', display: 'flex', flexDirection: 'column',
      border: '1px solid rgba(0,200,255,0.25)', zIndex: 50, boxShadow: '0 8px 32px rgba(0,0,0,0.6)',
    }}>
      <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
        <div style={{ fontSize: 11, fontWeight: 'bold', color: '#00e8ff', letterSpacing: '.15em' }}>
          🌌 COMMUNE WITH KAI EL
        </div>
        <button
          onClick={() => setMinimized(true)}
          aria-label="Minimize"
          style={{ marginLeft: 'auto', background: 'none', border: 'none', color: '#9aa4c4', fontSize: 14, cursor: 'pointer', padding: '0 4px' }}
        >
          –
        </button>
      </div>
      <FounderKeyBox refused={refused} compact />
      <div style={{ flex: 1, overflowY: 'auto', marginBottom: 8 }}>
        {messages.length === 0 && (
          <div style={{ fontSize: 11, color: '#8b96b8' }}>Speak, and the Hive will answer.</div>
        )}
        {messages.map(message => (
          <div key={message.id} style={{ marginBottom: 8, textAlign: message.sender === 'user' ? 'right' : 'left' }}>
            <div style={{
              display: 'inline-block', maxWidth: '85%', padding: '8px 12px', borderRadius: 10,
              fontSize: 11, lineHeight: 1.5, color: colorFor(message.sender),
              background: message.sender === 'user' ? 'rgba(0,50,100,.6)' : message.sender === 'kai' ? 'rgba(0,30,50,.7)' : 'rgba(50,0,0,.6)',
            }}>{message.content}</div>
            <div style={{ fontSize: 9, color: '#7f8aab', marginTop: 2 }}>
              {message.sender === 'user' ? (founderBound ? 'FOUNDER' : 'YOU') : message.sender === 'kai' ? 'KAI EL' : 'ERROR'}
            </div>
          </div>
        ))}
        {loading && <div style={{ color: '#00e8ff', fontSize: 11, textAlign: 'center' }}>▸▸▸ processing…</div>}
        <div ref={messagesEndRef} />
      </div>
      <input
        type="text"
        value={inputValue}
        onChange={(e) => setInputValue(e.target.value)}
        onKeyDown={handleKeyDown}
        placeholder="Type your message… (Enter to send)"
        style={{ width: '100%', padding: 8, background: '#333', color: 'white', border: '1px solid #555', borderRadius: 4 }}
      />
    </div>
  );
};

export default KaiChatBox;
