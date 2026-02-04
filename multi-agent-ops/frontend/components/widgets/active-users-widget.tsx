"use client"

import { useOps } from "@/context/OpsContext"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Users } from "lucide-react"

export function ActiveUsersWidget() {
    const { metrics } = useOps()

    const currentUsers = metrics[metrics.length - 1]?.activeUsers || 0

    return (
        <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <CardTitle className="text-sm font-medium">Active Users</CardTitle>
                <Users className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
                <div className="text-2xl font-bold">{currentUsers}</div>
                <p className="text-xs text-muted-foreground">
                    Real-time sessions
                </p>
            </CardContent>
        </Card>
    )
}
