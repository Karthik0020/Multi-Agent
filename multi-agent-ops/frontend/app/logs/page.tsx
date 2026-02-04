"use client"

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { useOps } from "@/context/OpsContext"
import { Terminal } from "lucide-react"

export default function LogsPage() {
    const { activities } = useOps()

    return (
        <div className="p-8 pb-20 max-w-7xl mx-auto space-y-8">
            <div>
                <h2 className="text-3xl font-bold">System Logs</h2>
                <p className="text-muted-foreground mt-2">searchable audit trail of all agent actions</p>
            </div>

            <Card className="bg-slate-950 border-slate-800">
                <CardHeader className="border-b border-slate-800">
                    <div className="flex items-center gap-2">
                        <Terminal className="w-5 h-5 text-slate-400" />
                        <CardTitle className="font-mono text-sm">/var/log/agents.log</CardTitle>
                    </div>
                </CardHeader>
                <CardContent className="p-0">
                    <div className="h-[600px] overflow-auto p-4 font-mono text-xs space-y-1">
                        {activities.length === 0 && (
                            <div className="text-slate-600 italic px-4">Waiting for log stream...</div>
                        )}
                        {activities.slice().reverse().map((act, i) => (
                            <div key={i} className="flex gap-4 hover:bg-slate-900/50 p-1 rounded transition-colors group">
                                <span className="text-slate-500 w-32 shrink-0">{new Date(act.timestamp).toISOString()}</span>
                                <span className={`w-32 shrink-0 font-bold ${act.agent.includes('Security') ? 'text-rose-400' :
                                        act.agent.includes('Monitor') ? 'text-sky-400' :
                                            'text-emerald-400'
                                    }`}>[{act.agent}]</span>
                                <span className="text-slate-300 group-hover:text-white transition-colors">
                                    {act.action} {act.details ? `- ${act.details}` : ''}
                                </span>
                            </div>
                        ))}
                    </div>
                </CardContent>
            </Card>
        </div>
    )
}
