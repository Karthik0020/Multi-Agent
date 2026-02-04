"use client"

import { useOps } from "@/context/OpsContext"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { AlertCircle } from "lucide-react"

export function IncidentsWidget() {
    const { incidents } = useOps()

    const activeIncidents = incidents.filter(i => i.status !== 'Resolved').length

    return (
        <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <CardTitle className="text-sm font-medium">Active Incidents</CardTitle>
                <AlertCircle className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
                <div className="text-2xl font-bold">{activeIncidents}</div>
                <p className="text-xs text-muted-foreground">
                    Requires attention
                </p>
            </CardContent>
        </Card>
    )
}
