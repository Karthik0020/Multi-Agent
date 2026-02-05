"use client";

import { useState, useEffect } from 'react';
import { Send, MessageSquare } from 'lucide-react';

export default function ChatWindow() {
    const [messages, setMessages] = useState<any[]>([
        { sender: "Coordinator", content: "System ready. How can I assist?", timestamp: new Date().toLocaleTimeString() }
    ]);
    const [input, setInput] = useState("");

    const handleSend = async (e: React.FormEvent) => {
        e.preventDefault();
        if (!input.trim()) return;

        const userMsg = { sender: "You", content: input, timestamp: new Date().toLocaleTimeString() };
        setMessages(prev => [...prev, userMsg]);
        const text = input;
        setInput("");

        try {
            // Check for Slash Commands
            if (text.startsWith("/audit")) {
                setMessages(prev => [...prev, { sender: "System", content: "🔍 Initiating Security Audit Workflow...", timestamp: new Date().toLocaleTimeString() }]);

                const res = await fetch('http://localhost:8000/api/workflows/security/audit', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ scope: "FULL_SYSTEM" })
                });

                const data = await res.json();

                if (data.status === "success") {
                    setMessages(prev => [...prev, {
                        sender: "SecurityAgent",
                        content: `✅ Audit Complete. Report: ${data.data.report || 'No issues found.'}`,
                        timestamp: new Date().toLocaleTimeString()
                    }]);
                } else {
                    throw new Error("Audit failed");
                }
            } else {
                // Normal Chat
                const res = await fetch('http://localhost:8000/api/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ sender: "User", content: text })
                });
                const data = await res.json();
                setMessages(prev => [...prev, { ...data, timestamp: new Date().toLocaleTimeString() }]);
            }
        } catch (err) {
            console.error(err);
            setMessages(prev => [...prev, { sender: "Error", content: "Command Execution Failed", timestamp: new Date().toLocaleTimeString() }]);
        }
    };

    return (
        <div className="glass-panel flex flex-col h-full overflow-hidden border-slate-800">
            <div className="p-4 border-b border-slate-800 bg-slate-900/50 flex items-center gap-2">
                <MessageSquare className="w-4 h-4 text-sky-400" />
                <span className="font-semibold text-sm">Coordinator Chat</span>
            </div>

            <div className="flex-1 overflow-y-auto p-4 space-y-4 no-scrollbar">
                {messages.map((m, i) => (
                    <div key={i} className={`flex flex-col ${m.sender === 'You' ? 'items-end' : 'items-start'}`}>
                        <div className={`px-3 py-2 rounded-2xl text-xs max-w-[90%] ${m.sender === 'You' ? 'bg-sky-500/20 text-sky-100 border border-sky-500/30' : 'bg-slate-800 text-slate-200 border border-slate-700/50'
                            }`}>
                            {m.content}
                        </div>
                        <span className="text-[9px] text-slate-500 mt-1 px-1 tracking-tighter">{m.timestamp}</span>
                    </div>
                ))}
            </div>

            <form onSubmit={handleSend} className="p-4 bg-slate-900/50 border-t border-slate-800 relative">
                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    placeholder="Type message..."
                    className="w-full bg-slate-950 border border-slate-700 rounded-xl px-4 py-2.5 text-xs focus:outline-none focus:border-sky-500/50 transition-all pr-10"
                />
                <button className="absolute right-6 top-6 text-sky-500 hover:text-sky-400">
                    <Send className="w-4 h-4" />
                </button>
            </form>
        </div>
    );
}
