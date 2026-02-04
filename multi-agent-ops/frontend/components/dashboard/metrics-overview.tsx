"use client"

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { OverviewChart } from "@/components/charts/overview-chart"
import { useOps } from "@/context/OpsContext"

export function MetricsOverview() {
    const { metrics } = useOps()

    return (
        <Card className="col-span-4">
            <CardHeader>
                <CardTitle>Overview</CardTitle>
            </CardHeader>
            <CardContent className="pl-2">
                <OverviewChart data={metrics} />
            </CardContent>
        </Card>
    )
}
