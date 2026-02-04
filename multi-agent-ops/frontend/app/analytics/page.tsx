"use client"

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Bar, BarChart, ResponsiveContainer, XAxis, YAxis, Tooltip } from "recharts"
import { useOps } from "@/context/OpsContext"

export default function AnalyticsPage() {
    const { metrics } = useOps()

    // Prepare aggregated data for charts
    const performanceData = metrics.slice(-20).map(m => ({
        name: m.name,
        cpu: m.cpu,
        memory: m.mem,
        load: (m.cpu + m.mem) / 2
    }))

    const networkData = metrics.slice(-20).map(m => ({
        name: m.name,
        in: m.netIn,
        out: m.netOut
    }))

    return (
        <div className="p-8 pb-20 max-w-7xl mx-auto space-y-8">
            <div>
                <h2 className="text-3xl font-bold">System Analytics</h2>
                <p className="text-muted-foreground mt-2">Deep dive into performance metrics and trends</p>
            </div>

            <div className="grid grid-cols-2 gap-6">
                <Card>
                    <CardHeader>
                        <CardTitle>Resource Utilization Distribution</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <ResponsiveContainer width="100%" height={300}>
                            <BarChart data={performanceData}>
                                <XAxis dataKey="name" hide />
                                <YAxis />
                                <Tooltip
                                    cursor={{ fill: 'rgba(255,255,255,0.05)' }}
                                    contentStyle={{ backgroundColor: '#0f172a', borderColor: '#1e293b' }}
                                />
                                <Bar dataKey="cpu" fill="#0ea5e9" radius={[4, 4, 0, 0]} />
                                <Bar dataKey="memory" fill="#6366f1" radius={[4, 4, 0, 0]} />
                            </BarChart>
                        </ResponsiveContainer>
                    </CardContent>
                </Card>

                <Card>
                    <CardHeader>
                        <CardTitle>Network Traffic Analysis</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <ResponsiveContainer width="100%" height={300}>
                            <BarChart data={networkData}>
                                <XAxis dataKey="name" hide />
                                <YAxis />
                                <Tooltip
                                    cursor={{ fill: 'rgba(255,255,255,0.05)' }}
                                    contentStyle={{ backgroundColor: '#0f172a', borderColor: '#1e293b' }}
                                />
                                <Bar dataKey="in" fill="#10b981" radius={[4, 4, 0, 0]} name="Inbound" />
                                <Bar dataKey="out" fill="#f43f5e" radius={[4, 4, 0, 0]} name="Outbound" />
                            </BarChart>
                        </ResponsiveContainer>
                    </CardContent>
                </Card>
            </div>
        </div>
    )
}
