"use client";

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { LayoutDashboard, AlertCircle, Users, MessageSquare, Activity } from 'lucide-react';

export default function Sidebar() {
    const pathname = usePathname();

    const navItems = [
        { name: 'Overview', href: '/dashboard', icon: LayoutDashboard },
        { name: 'Incidents', href: '/incidents', icon: AlertCircle },
        { name: 'Agents', href: '/agents', icon: Users },
        { name: 'Logs', href: '/logs', icon: MessageSquare },
        { name: 'Analytics', href: '/analytics', icon: Activity },
    ];

    return (
        <aside className="w-64 border-r border-slate-800 bg-slate-900/50 p-6 flex flex-col shrink-0">
            <div className="flex items-center gap-2 mb-10 px-2">
                <Activity className="text-sky-400 w-8 h-8" />
                <span className="font-bold text-xl tracking-tight">OpsCenter</span>
            </div>

            <nav className="space-y-2 flex-1">
                {navItems.map((item) => {
                    const isActive = pathname === item.href;
                    return (
                        <Link
                            key={item.name}
                            href={item.href}
                            className={`flex items-center gap-3 px-4 py-3 rounded-xl transition-all ${isActive
                                ? 'bg-sky-500/10 text-sky-400 border border-sky-500/20 shadow-lg shadow-sky-500/5'
                                : 'text-slate-400 hover:text-slate-100 hover:bg-slate-800/50'
                                }`}
                        >
                            <item.icon className="w-5 h-5" />
                            <span className="font-medium">{item.name}</span>
                        </Link>
                    );
                })}
            </nav>

            <div className="mt-auto p-4 glass-panel bg-sky-500/5 border-sky-500/10">
                <p className="text-[10px] uppercase tracking-widest text-sky-400 font-bold mb-1">System Load</p>
                <div className="h-1.5 w-full bg-slate-800 rounded-full overflow-hidden">
                    <div className="h-full bg-sky-500 w-1/3 animate-pulse"></div>
                </div>
            </div>
        </aside>
    );
}
