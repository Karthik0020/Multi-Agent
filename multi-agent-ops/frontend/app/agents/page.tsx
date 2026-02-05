"use client";

import { useOps } from "../../context/OpsContext";
import {
    Activity, Shield, Terminal, Zap, Server, Globe, Database, Smartphone,
    Lock, RefreshCw, Cpu, BrainCircuit, LineChart, Eye, Search
} from 'lucide-react';
import { useState } from "react";

export default function AgentsPage() {
    const { agents } = useOps();
    const [searchTerm, setSearchTerm] = useState("");

    const getAgentIcon = (name: string) => {
        switch (name) {
            case 'MonitoringAgent': return <Activity className="w-8 h-8 text-sky-400" />;
            case 'IncidentAgent': return <Shield className="w-8 h-8 text-rose-400" />;
            case 'LogAgent': return <Terminal className="w-8 h-8 text-emerald-400" />;
            case 'CoordinatorAgent': return <Cpu className="w-8 h-8 text-indigo-400" />;
            case 'LearningAgent': return <BrainCircuit className="w-8 h-8 text-amber-400" />;
            case 'SecurityAgent': return <Lock className="w-8 h-8 text-red-500" />;
            case 'DatabaseAgent': return <Database className="w-8 h-8 text-blue-400" />;
            case 'NetworkAgent': return <Globe className="w-8 h-8 text-purple-400" />;
            case 'DeploymentAgent': return <RefreshCw className="w-8 h-8 text-orange-400" />;
            case 'PerformanceAgent': return <Zap className="w-8 h-8 text-yellow-400" />;
            case 'CostAgent': return <Smartphone className="w-8 h-8 text-green-400" />; // Utilizing Smartphone as placeholder or similar
            case 'CapacityAgent': return <LineChart className="w-8 h-8 text-pink-400" />;
            case 'CommunicationAgent': return <RefreshCw className="w-8 h-8 text-teal-400" />;
            default: return <Server className="w-8 h-8 text-slate-400" />;
        }
    };

    const getAgentDesc = (name: string) => {
        if (name.includes('Monitor')) return 'Deep telemetry observation across CPU, Memory, and I/O headers.';
        if (name.includes('Incident')) return 'Automated triage and severity scoring engine for system alerts.';
        if (name.includes('Log')) return 'Natural Language Processing (NLP) pattern matching on log streams.';
        if (name.includes('Coordinator')) return 'Central orchestration brain managing the agent mesh.';
        if (name.includes('Learning')) return 'RAG-based knowledge retention of past incident resolutions.';
        if (name.includes('Security')) return 'Intrusion detection system (IDS) and automated IP blocking.';
        if (name.includes('Database')) return 'Query performance analyzer and connection pool optimizer.';
        if (name.includes('Network')) return 'Multi-region latency tracking and packet loss detection.';
        if (name.includes('Deployment')) return 'Blue/Green deployment orchestrator with auto-rollback.';
        if (name.includes('Performance')) return 'Code profiling and latency bottleneck analysis.';
        if (name.includes('Cost')) return 'Cloud resource auditing and FinOps optimization recommendations.';
        if (name.includes('Capacity')) return 'Resource forecasting and scaling plan generation.';
        if (name.includes('Communication')) return 'Stakeholder notification and status page updates.';
        return 'Specialized operational task execution.';
    }

    const filteredAgents = agents.filter(a =>
        a.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        a.role.toLowerCase().includes(searchTerm.toLowerCase())
    );

    return (
        <div className="p-8 pb-20 max-w-7xl mx-auto">
            <div className="flex flex-col md:flex-row md:items-end justify-between mb-12 gap-6">
                <div>
                    <h2 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-emerald-400 to-cyan-500">
                        Agent Registry v2.0
                    </h2>
                    <p className="text-slate-400 text-sm mt-2">
                        Status and capabilities of the autonomous workforce
                    </p>
                </div>

                <div className="relative w-full md:w-64">
                    <input
                        type="text"
                        placeholder="Find agent..."
                        value={searchTerm}
                        onChange={(e) => setSearchTerm(e.target.value)}
                        className="w-full bg-slate-900/50 border border-slate-700 rounded-xl pl-10 pr-4 py-2.5 text-sm focus:outline-none focus:border-emerald-500/50 transition-all text-slate-200"
                    />
                    <Search className="absolute left-3 top-2.5 w-4 h-4 text-slate-500" />
                </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
                {filteredAgents.map((agent: any) => (
                    <div key={agent.name} className="glass-panel p-6 group hover:border-emerald-500/30 transition-all hover:translate-y-[-2px] hover:shadow-2xl hover:shadow-emerald-500/5 flex flex-col justify-between h-full">
                        <div>
                            <div className="flex justify-between items-start mb-5">
                                <div className="p-3 bg-slate-800/50 rounded-2xl group-hover:bg-slate-800 transition-colors border border-slate-700/50 group-hover:border-slate-600">
                                    {getAgentIcon(agent.name)}
                                </div>
                                <div className="flex flex-col items-end gap-1">
                                    <div className="flex items-center gap-1.5 px-2 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/20">
                                        <div className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse"></div>
                                        <span className="text-[10px] text-emerald-500 font-bold uppercase tracking-wider">Online</span>
                                    </div>
                                </div>
                            </div>

                            <h3 className="font-bold text-lg mb-1.5 text-slate-100">{agent.name}</h3>
                            <p className="text-slate-500 text-[10px] font-bold uppercase tracking-widest mb-4 border-b border-slate-800 pb-4">
                                {agent.role}
                            </p>

                            <p className="text-xs text-slate-400 mb-6 leading-relaxed">
                                {getAgentDesc(agent.name)}
                            </p>
                        </div>

                        <div className="pt-4 border-t border-slate-800 flex justify-between items-center text-[9px] uppercase font-bold tracking-tighter text-slate-500">
                            <span className="group-hover:text-slate-400 transition-colors">Latency: {Math.floor(Math.random() * 8) + 2}ms</span>
                            <span className="group-hover:text-emerald-500 transition-colors">Health: 100%</span>
                        </div>
                    </div>
                ))}
            </div>

            {filteredAgents.length === 0 && (
                <div className="text-center py-20 opacity-50">
                    <p className="text-slate-500 text-lg">No agents found matching "{searchTerm}"</p>
                </div>
            )}
        </div>
    );
}
