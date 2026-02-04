export interface Metric {
    timestamp: string;
    cpu: number;
    memory: number;
    disk: number;
    networkIn: number;
    networkOut: number;
    activeProcesses: number;
}

export interface Incident {
    id: string;
    title: string;
    severity: 'Critical' | 'High' | 'Medium' | 'Low';
    status: 'Open' | 'Investigating' | 'Resolved';
    description: string;
    created_at: string;
    assigned_agent?: string;
    logs: string[];
}

export interface Agent {
    name: string;
    role: string;
    status: 'Active' | 'Idle' | 'Offline' | 'Error';
    last_active: string;
    version: string;
}

export interface SecurityEvent {
    id: string;
    type: string;
    severity: string;
    source_ip: string;
    timestamp: string;
    status: string;
}
