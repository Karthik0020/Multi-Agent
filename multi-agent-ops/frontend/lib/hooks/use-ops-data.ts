"use client"

import * as React from "react"
import { useOps } from "@/context/OpsContext"

export function useAgentStatus(agentName: string) {
    const { agents } = useOps()
    const agent = agents.find(a => a.name === agentName)

    return {
        isActive: agent?.status === 'Active',
        status: agent?.status || 'Unknown',
        lastActive: agent?.last_active
    }
}

export function useIncidentStats() {
    const { incidents } = useOps()

    return {
        total: incidents.length,
        active: incidents.filter(i => i.status !== 'Resolved').length,
        resolved: incidents.filter(i => i.status === 'Resolved').length,
        critical: incidents.filter(i => i.severity === 'Critical' && i.status !== 'Resolved').length
    }
}
