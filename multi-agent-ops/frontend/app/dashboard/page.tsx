"use client";

import { useOps } from "../../context/OpsContext";
import {
    Activity, Shield, Terminal, Zap, Server, Database,
    TrendingUp, Users, Gauge, Network, AlertTriangle
} from 'lucide-react';
import {
    AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip,
    ResponsiveContainer, LineChart, Line, BarChart, Bar
} from 'recharts';
import ChatWindow from '../../components/ChatWindow';

export default function Dashboard() {
    const {
        metrics,
        agents,
        activities,
        wsStatus,
        securityEvents,
        deployment,
        predictions,
        learningKbSize
    } = useOps();

    // Calculate stats
    const latestMetrics = metrics[metrics.length - 1] || {};
    const cpuUsage = latestMetrics.cpu || 0;
    const memUsage = latestMetrics.mem || 0;
    const activeUsers = latestMetrics.activeUsers || 0;
    const dbQps = latestMetrics.dbQps || 0;

    return (
        <div className="p-8 pb-20">
            {/* Header */}
            <div className="flex justify-between items-center mb-8">
                <div>
                    <h2 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-sky-400 via-indigo-500 to-purple-500">
                        Mission Control
                    </h2>
                    <p className="text-slate-400 text-xs uppercase tracking-widest mt-1">
                        11-Agent Autonomous Mesh • Real-time Telemetry
                    </p>
                </div>
                <div className="flex gap-3 items-center">
                    <div className={`px-4 py-2 rounded-xl text-xs font-mono flex items-center gap-2 border transition-all ${wsStatus === 'connected'
                            ? 'bg-emerald-500/10 border-emerald-500/20 text-emerald-400'
                            : 'bg-rose-500/10 border-rose-500/20 text-rose-400 animate-pulse'
                        }`}>
                        <div className={`w-2 h-2 rounded-full ${wsStatus === 'connected'
                                ? 'bg-emerald-500 shadow-[0_0_8px_#10b981]'
                                : 'bg-rose-500'
                            }`}></div>
                        {wsStatus.toUpperCase()}
                    </div>
                </div>
            </div>

            <div className="grid grid-cols-12 gap-6">

                {/* Main Content Area */}
                <div className="col-span-12 lg:col-span-8 space-y-6">

                    {/* KPI Cards Row */}
                    <div className="grid grid-cols-4 gap-4">
                        <div className="metric-card group hover:border-sky-500/50">
                            <div className="flex items-center justify-between mb-2">
                                <Gauge className="w-5 h-5 text-sky-400" />
                                <span className="text-[10px] text-slate-500 uppercase">CPU</span>
                            </div>
                            <div className="text-2xl font-bold text-sky-400">{cpuUsage.toFixed(1)}%</div>
                            <div className="mt-2 h-1 bg-slate-800 rounded-full overflow-hidden">
                                <div
                                    className="h-full bg-sky-500 transition-all duration-500"
                                    style={{ width: `${Math.min(cpuUsage, 100)}%` }}
                                ></div>
                            </div>
                        </div>

                        <div className="metric-card group hover:border-indigo-500/50">
                            <div className="flex items-center justify-between mb-2">
                                <Server className="w-5 h-5 text-indigo-400" />
                                <span className="text-[10px] text-slate-500 uppercase">RAM</span>
                            </div>
                            <div className="text-2xl font-bold text-indigo-400">{memUsage.toFixed(1)}%</div>
                            <div className="mt-2 h-1 bg-slate-800 rounded-full overflow-hidden">
                                <div
                                    className="h-full bg-indigo-500 transition-all duration-500"
                                    style={{ width: `${Math.min(memUsage, 100)}%` }}
                                ></div>
                            </div>
                        </div>

                        <div className="metric-card group hover:border-emerald-500/50">
                            <div className="flex items-center justify-between mb-2">
                                <Users className="w-5 h-5 text-emerald-400" />
                                <span className="text-[10px] text-slate-500 uppercase">Users</span>
                            </div>
                            <div className="text-2xl font-bold text-emerald-400">{activeUsers}</div>
                            <div className="text-[10px] text-slate-500 mt-1">Active Sessions</div>
                        </div>

                        <div className="metric-card group hover:border-amber-500/50">
                            <div className="flex items-center justify-between mb-2">
                                <Database className="w-5 h-5 text-amber-400" />
                                <span className="text-[10px] text-slate-500 uppercase">DB QPS</span>
                            </div>
                            <div className="text-2xl font-bold text-amber-400">{dbQps.toFixed(0)}</div>
                            <div className="text-[10px] text-slate-500 mt-1">Queries/sec</div>
                        </div>
                    </div>

                    {/* Main Performance Chart */}
                    <div className="metric-card h-80 relative overflow-hidden">
                        <div className="absolute top-0 right-0 p-4 opacity-5 pointer-events-none">
                            <Activity className="w-40 h-40 text-sky-500" />
                        </div>
                        <div className="flex justify-between items-center mb-6 relative z-10">
                            <h3 className="font-semibold flex items-center gap-2">
                                <TrendingUp className="w-4 h-4 text-sky-400" />
                                System Performance Pipeline
                            </h3>
                            <div className="flex gap-4 text-[10px] font-mono uppercase tracking-widest text-slate-500">
                                <span className="flex items-center gap-1.5">
                                    <div className="w-2 h-2 bg-sky-500 rounded-full"></div> CPU
                                </span>
                                <span className="flex items-center gap-1.5">
                                    <div className="w-2 h-2 bg-indigo-500 rounded-full"></div> Memory
                                </span>
                                <span className="flex items-center gap-1.5">
                                    <div className="w-2 h-2 bg-emerald-500 rounded-full"></div> Network
                                </span>
                            </div>
                        </div>
                        <div className="h-56">
                            <ResponsiveContainer width="100%" height="100%">
                                <AreaChart data={metrics}>
                                    <defs>
                                        <linearGradient id="cpuGrad" x1="0" y1="0" x2="0" y2="1">
                                            <stop offset="5%" stopColor="#0ea5e9" stopOpacity={0.3} />
                                            <stop offset="95%" stopColor="#0ea5e9" stopOpacity={0} />
                                        </linearGradient>
                                        <linearGradient id="memGrad" x1="0" y1="0" x2="0" y2="1">
                                            <stop offset="5%" stopColor="#6366f1" stopOpacity={0.3} />
                                            <stop offset="95%" stopColor="#6366f1" stopOpacity={0} />
                                        </linearGradient>
                                        <linearGradient id="netGrad" x1="0" y1="0" x2="0" y2="1">
                                            <stop offset="5%" stopColor="#10b981" stopOpacity={0.2} />
                                            <stop offset="95%" stopColor="#10b981" stopOpacity={0} />
                                        </linearGradient>
                                    </defs>
                                    <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" vertical={false} />
                                    <XAxis dataKey="name" hide />
                                    <YAxis stroke="#475569" fontSize={10} axisLine={false} tickLine={false} domain={[0, 100]} />
                                    <Tooltip
                                        contentStyle={{
                                            backgroundColor: '#0f172a',
                                            border: '1px solid #334155',
                                            borderRadius: '12px',
                                            fontSize: '12px'
                                        }}
                                    />
                                    <Area type="monotone" dataKey="cpu" stroke="#0ea5e9" strokeWidth={2} fill="url(#cpuGrad)" />
                                    <Area type="monotone" dataKey="mem" stroke="#6366f1" strokeWidth={2} fill="url(#memGrad)" />
                                </AreaChart>
                            </ResponsiveContainer>
                        </div>
                    </div>

                    {/* Secondary Metrics Grid */}
                    <div className="grid grid-cols-1 md:grid-cols-3 gap-6">

                        {/* Security Panel */}
                        <div className="metric-card relative group hover:border-rose-500/30 transition-all">
                            <div className="flex justify-between items-start mb-4">
                                <h3 className="text-sm font-semibold flex items-center gap-2 text-rose-400">
                                    <Shield className="w-4 h-4" /> Security
                                </h3>
                                <div className="px-2 py-0.5 bg-rose-500/10 border border-rose-500/20 text-rose-400 text-[10px] rounded uppercase font-bold">
                                    {securityEvents.length > 0 ? 'Alert' : 'Secure'}
                                </div>
                            </div>
                            <div className="space-y-3">
                                <div className="flex justify-between items-center text-xs">
                                    <span className="text-slate-400">Threats Blocked</span>
                                    <span className="font-mono text-rose-400 font-bold">{securityEvents.length}</span>
                                </div>
                                <div className="flex justify-between items-center text-xs">
                                    <span className="text-slate-400">Active Rules</span>
                                    <span className="font-mono text-emerald-400">142</span>
                                </div>
                                {securityEvents.length > 0 && (
                                    <div className="mt-2 p-2 bg-rose-500/5 border border-rose-500/10 rounded text-[10px] text-rose-300">
                                        Latest: {securityEvents[securityEvents.length - 1]?.type || 'Unknown'}
                                    </div>
                                )}
                            </div>
                        </div>

                        {/* Deployment Panel */}
                        <div className="metric-card group hover:border-sky-500/30 transition-all">
                            <div className="flex justify-between items-start mb-4">
                                <h3 className="text-sm font-semibold flex items-center gap-2 text-sky-400">
                                    <Zap className="w-4 h-4" /> Deployment
                                </h3>
                                <div className={`px-2 py-0.5 border text-[10px] rounded uppercase font-bold ${deployment?.state === 'DEPLOYING'
                                        ? 'bg-amber-500/10 border-amber-500/20 text-amber-400'
                                        : 'bg-emerald-500/10 border-emerald-500/20 text-emerald-400'
                                    }`}>
                                    {deployment?.state || 'IDLE'}
                                </div>
                            </div>
                            <div className="space-y-3">
                                <div className="flex justify-between items-center text-xs">
                                    <span className="text-slate-400">Version</span>
                                    <span className="font-mono text-sky-400">{deployment?.version || 'v1.0.0'}</span>
                                </div>
                                {deployment?.state === 'DEPLOYING' && (
                                    <div className="mt-2">
                                        <div className="flex justify-between text-[10px] text-slate-500 mb-1">
                                            <span>Progress</span>
                                            <span>{deployment?.progress || 0}%</span>
                                        </div>
                                        <div className="w-full bg-slate-800 rounded-full h-1.5 overflow-hidden">
                                            <div
                                                className="bg-sky-500 h-full transition-all duration-500"
                                                style={{ width: `${deployment?.progress || 0}%` }}
                                            ></div>
                                        </div>
                                    </div>
                                )}
                            </div>
                        </div>

                        {/* AI Insights Panel */}
                        <div className="metric-card group hover:border-purple-500/30 transition-all">
                            <div className="flex justify-between items-start mb-4">
                                <h3 className="text-sm font-semibold flex items-center gap-2 text-purple-400">
                                    <TrendingUp className="w-4 h-4" /> Forecast
                                </h3>
                            </div>
                            <div className="space-y-3">
                                {predictions ? (
                                    <>
                                        <div className="flex justify-between items-center text-xs">
                                            <span className="text-slate-400">Trend</span>
                                            <span className={`font-mono font-bold ${predictions.trend?.includes('Increasing') ? 'text-amber-400' : 'text-emerald-400'
                                                }`}>
                                                {predictions.trend || 'Stable'}
                                            </span>
                                        </div>
                                        <div className="flex justify-between items-center text-xs">
                                            <span className="text-slate-400">Confidence</span>
                                            <span className="font-mono text-purple-400">{predictions.confidence || 'N/A'}</span>
                                        </div>
                                        <div className="mt-2 p-2 bg-purple-500/5 border border-purple-500/10 rounded text-[10px] text-purple-300">
                                            Predicted Load: {predictions.predicted_load?.toFixed(1) || 'N/A'}%
                                        </div>
                                    </>
                                ) : (
                                    <div className="text-xs text-slate-500 italic">Collecting baseline data...</div>
                                )}
                                <div className="flex justify-between items-center text-xs pt-2 border-t border-slate-800">
                                    <span className="text-slate-400">KB Records</span>
                                    <span className="font-mono text-indigo-400">{learningKbSize}</span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Sidebar */}
                <div className="col-span-12 lg:col-span-4 space-y-6">

                    {/* Chat Window */}
                    <div className="h-[480px]">
                        <ChatWindow />
                    </div>

                    {/* Activity Feed */}
                    <div className="metric-card">
                        <h3 className="text-xs font-bold uppercase tracking-widest text-slate-500 mb-4 flex items-center gap-2">
                            <Terminal className="w-4 h-4" /> Agent Execution Log
                        </h3>
                        <div className="space-y-2 h-64 overflow-y-auto no-scrollbar font-mono text-[10px]">
                            {activities.slice().reverse().slice(0, 20).map((act: any, i: number) => (
                                <div key={i} className="flex gap-2 items-start border-l-2 border-slate-700 pl-3 py-1 opacity-70 hover:opacity-100 hover:border-sky-500 transition-all group">
                                    <span className="text-slate-500 shrink-0 group-hover:text-sky-400">
                                        {act.timestamp?.split('T')[1]?.split('.')[0] || '00:00:00'}
                                    </span>
                                    <div className="flex-1">
                                        <span className={`font-bold ${act.agent?.includes('Security') ? 'text-rose-400' :
                                                act.agent?.includes('Monitor') ? 'text-sky-400' :
                                                    act.agent?.includes('Database') ? 'text-amber-400' :
                                                        'text-indigo-400'
                                            }`}>
                                            [{act.agent}]
                                        </span>
                                        <span className="text-slate-300 ml-2">{act.action}</span>
                                    </div>
                                </div>
                            ))}
                            {activities.length === 0 && (
                                <div className="text-center text-slate-600 italic py-8">
                                    Waiting for agent activity...
                                </div>
                            )}
                        </div>
                    </div>

                    {/* Agent Status Mini Panel */}
                    <div className="metric-card bg-gradient-to-br from-slate-900/50 to-slate-800/30">
                        <div className="flex items-center justify-between mb-3">
                            <h3 className="text-xs font-bold uppercase tracking-widest text-slate-400">
                                Agent Mesh
                            </h3>
                            <div className="px-2 py-0.5 bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-[9px] rounded uppercase font-bold">
                                {agents.length} Online
                            </div>
                        </div>
                        <div className="grid grid-cols-3 gap-2">
                            {agents.slice(0, 9).map((agent: any) => (
                                <div
                                    key={agent.name}
                                    className="p-2 bg-slate-800/50 rounded border border-slate-700/50 hover:border-sky-500/30 transition-all group"
                                >
                                    <div className="flex items-center justify-between">
                                        <div className="w-1.5 h-1.5 rounded-full bg-emerald-500 group-hover:shadow-[0_0_6px_#10b981]"></div>
                                        <span className="text-[8px] text-slate-500 uppercase">{agent.name.replace('Agent', '')}</span>
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>
                </div>

            </div>
        </div>
    );
}
