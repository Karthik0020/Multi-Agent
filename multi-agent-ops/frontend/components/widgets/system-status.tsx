"use client"

import { useOps } from "@/context/OpsContext"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Activity } from "lucide-react"

export function SystemStatus() {
    const { agents, wsStatus } = useOps()

    const activeAgents = agents.filter(a => a.status === 'Active').length
    const totalAgents = agents.length

    return (
        <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <CardTitle className="text-sm font-medium">System Status</CardTitle>
                <Activity className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
                <div className="text-2xl font-bold">
                    {wsStatus === 'connected' ? 'Operational' : 'Disconnected'}
                </div>
                <p className="text-xs text-muted-foreground">
                    {activeAgents}/{totalAgents} Agents Online
                </p>
            </CardContent>
        </Card>
    )
}
