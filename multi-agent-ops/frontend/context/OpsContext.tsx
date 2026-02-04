"use client";

import React, { createContext, useContext, useState, useEffect, useRef } from 'react';

interface SystemState {
    metrics: any[];
    incidents: any[];
    agents: any[];
    activities: any[];
    wsStatus: string;
    securityEvents: any[];
    deployment: any;
    predictions: any;
    learningKbSize: number;
}

const OpsContext = createContext<SystemState | null>(null);

export function OpsProvider({ children }: { children: React.ReactNode }) {
    const [state, setState] = useState<SystemState>({
        metrics: [],
        incidents: [],
        agents: [],
        activities: [],
        wsStatus: 'connecting',
        securityEvents: [],
        deployment: {},
        predictions: null,
        learningKbSize: 0
    });

    const ws = useRef<WebSocket | null>(null);
    const reconnectTimeout = useRef<NodeJS.Timeout | null>(null);

    useEffect(() => {
        const connect = () => {
            try {
                const socket = new WebSocket('ws://localhost:8000/ws/updates');

                socket.onopen = () => {
                    console.log('✅ Connected to backend');
                    setState(s => ({ ...s, wsStatus: 'connected' }));
                };

                socket.onmessage = (event) => {
                    try {
                        const payload = JSON.parse(event.data);

                        if (payload.type === 'INITIAL_STATE' || payload.type === 'SYSTEM_UPDATE') {
                            const { data } = payload;

                            setState(prev => ({
                                ...prev,
                                agents: data.agents || [],
                                incidents: data.incidents || [],
                                activities: data.activity || [],
                                securityEvents: data.security_events || [],
                                deployment: data.deployment || {},
                                predictions: data.predictions || null,
                                learningKbSize: data.learning_kb_size || 0,
                                metrics: data.metrics_history ? data.metrics_history.map((m: any) => ({
                                    name: m.name || new Date(m.timestamp).toLocaleTimeString(),
                                    cpu: m.cpu_usage || 0,
                                    mem: m.memory_usage || 0,
                                    disk: m.disk_usage || 0,
                                    netIn: m.network_throughput_in || 0,
                                    netOut: m.network_throughput_out || 0,
                                    dbQps: m.db_qps || 0,
                                    dbLatency: m.db_latency || 0,
                                    uxLcp: m.ux_lcp || 0,
                                    activeUsers: m.active_users || 0
                                })) : prev.metrics
                            }));
                        }
                    } catch (err) {
                        console.error('Error parsing WebSocket message:', err);
                    }
                };

                socket.onerror = (error) => {
                    console.error('WebSocket error:', error);
                };

                socket.onclose = () => {
                    console.log('🔌 Disconnected from backend');
                    setState(s => ({ ...s, wsStatus: 'disconnected' }));

                    // Attempt reconnection
                    reconnectTimeout.current = setTimeout(() => {
                        console.log('🔄 Attempting to reconnect...');
                        connect();
                    }, 3000);
                };

                ws.current = socket;
            } catch (err) {
                console.error('Failed to create WebSocket:', err);
                setState(s => ({ ...s, wsStatus: 'error' }));
            }
        };

        connect();

        return () => {
            if (reconnectTimeout.current) {
                clearTimeout(reconnectTimeout.current);
            }
            if (ws.current) {
                ws.current.close();
            }
        };
    }, []);

    return (
        <OpsContext.Provider value={state}>
            {children}
        </OpsContext.Provider>
    );
}

export const useOps = () => {
    const context = useContext(OpsContext);
    if (!context) {
        throw new Error('useOps must be used within OpsProvider');
    }
    return context;
};
