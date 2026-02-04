"use client";

import { useOps } from "../../context/OpsContext";
import { AlertCircle, Clock, CheckCircle, ArrowRight, Shield, Database, Network, Zap, XCircle } from 'lucide-react';
import { useState } from 'react';

export default function IncidentsPage() {
    const { incidents } = useOps();
    const [filter, setFilter] = useState<'all' | 'active' | 'resolved'>('all');

    const resolveIncident = async (id: string) => {
        try {
            const response = await fetch(`http://localhost:8000/incidents/resolve/${id}`, {
                method: 'POST'
            });
            if (response.ok) {
                console.log(`Incident ${id} resolved`);
            }
        } catch (err) {
            console.error('Failed to resolve incident:', err);
        }
    };

    const filteredIncidents = incidents.filter(inc => {
        if (filter === 'active') return inc.status !== 'Resolved';
        if (filter === 'resolved') return inc.status === 'Resolved';
        return true;
    });

    const activeCount = incidents.filter(i => i.status !== 'Resolved').length;
    const resolvedCount = incidents.length - activeCount;

    const getSeverityColor = (severity: string) => {
        switch (severity) {
            case 'Critical': return 'border-rose-500 bg-rose-500/5';
            case 'High': return 'border-orange-500 bg-orange-500/5';
            case 'Medium': return 'border-amber-500 bg-amber-500/5';
            default: return 'border-sky-500 bg-sky-500/5';
        }
    };

    const getAgentIcon = (agentName: string) => {
        if (agentName?.includes('Security')) return <Shield className="w-4 h-4 text-rose-400" />;
        if (agentName?.includes('Database')) return <Database className="w-4 h-4 text-amber-400" />;
        if (agentName?.includes('Network')) return <Network className="w-4 h-4 text-purple-400" />;
        return <Zap className="w-4 h-4 text-sky-400" />;
    };

    return (
        <div className="p-8 pb-20 max-w-7xl mx-auto">

            {/* Header */}
            <div className="flex justify-between items-end mb-10">
                <div>
                    <h2 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-rose-400 to-orange-500">
                        Incident Management
                    </h2>
                    <p className="text-slate-400 text-sm mt-1">
                        AI-driven anomaly detection and automated triage
                    </p>
                </div>
                <div className="flex gap-4 items-center">
                    <div className="text-right">
                        <div className="text-xs text-slate-500 uppercase tracking-widest">Total Incidents</div>
                        <div className="text-2xl font-bold text-slate-300">{incidents.length}</div>
                    </div>
                    <div className="text-right">
                        <div className="text-xs text-slate-500 uppercase tracking-widest">Active</div>
                        <div className="text-2xl font-bold text-rose-400">{activeCount}</div>
                    </div>
                    <div className="text-right">
                        <div className="text-xs text-slate-500 uppercase tracking-widest">Resolved</div>
                        <div className="text-2xl font-bold text-emerald-400">{resolvedCount}</div>
                    </div>
                </div>
            </div>

            {/* Filter Tabs */}
            <div className="flex gap-2 mb-6">
                {(['all', 'active', 'resolved'] as const).map(f => (
                    <button
                        key={f}
                        onClick={() => setFilter(f)}
                        className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${filter === f
                                ? 'bg-sky-500/20 text-sky-400 border border-sky-500/30'
                                : 'bg-slate-800/50 text-slate-400 border border-slate-700/50 hover:border-slate-600'
                            }`}
                    >
                        {f.charAt(0).toUpperCase() + f.slice(1)}
                        {f === 'active' && ` (${activeCount})`}
                        {f === 'resolved' && ` (${resolvedCount})`}
                    </button>
                ))}
            </div>

            {/* Incidents List */}
            <div className="space-y-4">
                {filteredIncidents.length === 0 ? (
                    <div className="glass-panel p-20 flex flex-col items-center justify-center opacity-50">
                        <CheckCircle className="w-16 h-16 text-emerald-500 mb-4" />
                        <p className="text-xl font-medium text-slate-300">All Clear</p>
                        <p className="text-sm text-slate-500 mt-2">
                            {filter === 'all'
                                ? 'No incidents detected'
                                : filter === 'active'
                                    ? 'No active incidents'
                                    : 'No resolved incidents'}
                        </p>
                    </div>
                ) : (
                    filteredIncidents.slice().reverse().map((inc: any) => (
                        <div
                            key={inc.id}
                            className={`glass-panel p-6 border-l-4 transition-all hover:translate-x-1 ${inc.status === 'Resolved'
                                    ? 'border-l-emerald-500/50 opacity-60'
                                    : getSeverityColor(inc.severity)
                                }`}
                        >
                            <div className="flex justify-between items-start">
                                <div className="flex-1">

                                    {/* Header Row */}
                                    <div className="flex items-center gap-3 mb-3">
                                        <span className="text-[10px] font-mono py-1 px-2 bg-slate-800 rounded text-slate-400 border border-slate-700">
                                            #{inc.id}
                                        </span>
                                        <h3 className="font-bold text-lg text-slate-100">{inc.title}</h3>
                                        <span className={`px-3 py-1 rounded-full text-[10px] uppercase font-bold tracking-wider border ${inc.severity === 'Critical' ? 'bg-rose-500/10 text-rose-500 border-rose-500/20' :
                                                inc.severity === 'High' ? 'bg-orange-500/10 text-orange-500 border-orange-500/20' :
                                                    inc.severity === 'Medium' ? 'bg-amber-500/10 text-amber-500 border-amber-500/20' :
                                                        'bg-sky-500/10 text-sky-500 border-sky-500/20'
                                            }`}>
                                            {inc.severity}
                                        </span>
                                        {inc.status === 'Resolved' && (
                                            <span className="px-3 py-1 rounded-full text-[10px] uppercase font-bold tracking-wider bg-emerald-500/10 text-emerald-500 border border-emerald-500/20">
                                                Resolved
                                            </span>
                                        )}
                                    </div>

                                    {/* Description */}
                                    <p className="text-sm text-slate-400 mb-4 leading-relaxed">{inc.description}</p>

                                    {/* Metadata Row */}
                                    <div className="flex gap-6 items-center">
                                        <div className="flex items-center gap-2 text-[10px] text-slate-500 font-mono uppercase">
                                            <Clock className="w-3 h-3" />
                                            {inc.created_at ? new Date(inc.created_at).toLocaleString() : 'Just now'}
                                        </div>
                                        {inc.assigned_agent && (
                                            <div className="flex items-center gap-2 text-[10px] font-mono uppercase font-bold">
                                                {getAgentIcon(inc.assigned_agent)}
                                                <span className="text-sky-400">{inc.assigned_agent}</span>
                                            </div>
                                        )}
                                    </div>

                                    {/* Logs/Evidence Section */}
                                    {inc.logs && inc.logs.length > 0 && (
                                        <div className="mt-4 p-4 bg-slate-950/50 rounded-lg border border-slate-800/50">
                                            <div className="text-[10px] text-slate-500 uppercase font-bold mb-2 tracking-widest flex items-center gap-2">
                                                <AlertCircle className="w-3 h-3" />
                                                Forensic Evidence
                                            </div>
                                            <div className="space-y-1.5">
                                                {inc.logs.slice(0, 3).map((log: string, idx: number) => (
                                                    <div key={idx} className="text-[11px] font-mono text-slate-300 flex gap-2 items-start">
                                                        <span className="text-sky-500 shrink-0">»</span>
                                                        <span className="flex-1">{log}</span>
                                                    </div>
                                                ))}
                                            </div>
                                        </div>
                                    )}
                                </div>

                                {/* Action Button */}
                                <div className="flex flex-col gap-2 ml-6">
                                    {inc.status !== 'Resolved' ? (
                                        <button
                                            onClick={() => resolveIncident(inc.id)}
                                            className="px-5 py-2.5 bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 rounded-lg text-xs font-bold hover:bg-emerald-500 hover:text-white transition-all flex items-center gap-2 group"
                                        >
                                            <CheckCircle className="w-4 h-4 group-hover:scale-110 transition-transform" />
                                            Resolve
                                        </button>
                                    ) : (
                                        <div className="px-5 py-2.5 bg-slate-800/50 text-slate-500 rounded-lg text-xs font-bold flex items-center gap-2">
                                            <CheckCircle className="w-4 h-4" />
                                            Closed
                                        </div>
                                    )}
                                </div>
                            </div>
                        </div>
                    ))
                )}
            </div>
        </div>
    );
}
