"use client"

import * as React from "react"
import type { TooltipProps } from "recharts"

export function ChartTooltip({ active, payload, label }: TooltipProps<number, string>) {
    if (active && payload && payload.length) {
        return (
            <div className="rounded-lg border bg-background p-2 shadow-sm">
                <div className="grid grid-cols-2 gap-2">
                    <div className="flex flex-col">
                        <span className="text-[0.70rem] uppercase text-muted-foreground">
                            {label}
                        </span>
                    </div>
                </div>
                <div className="grid grid-cols-2 gap-2 mt-2">
                    {payload.map((item, index) => (
                        <div key={index} className="flex flex-col">
                            <span className="text-[0.70rem] uppercase text-muted-foreground">
                                {item.name}
                            </span>
                            <span className="font-bold text-muted-foreground">
                                {item.value}
                            </span>
                        </div>
                    ))}
                </div>
            </div>
        )
    }

    return null
}
