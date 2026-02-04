import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "../globals.css";
import { OpsProvider } from "../context/OpsContext";
import Sidebar from "../components/Sidebar";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
    title: "Multi-Agent Ops Center",
    description: "Autonomous Agent Operations Hub",
};

export default function RootLayout({
    children,
}: Readonly<{
    children: React.ReactNode;
}>) {
    return (
        <html lang="en" className="dark">
            <body className={`${inter.className} bg-slate-950 text-slate-100 antialiased`}>
                <OpsProvider>
                    <div className="flex h-screen overflow-hidden">
                        <Sidebar />
                        <main className="flex-1 overflow-y-auto bg-[url('/grid.svg')] bg-center [mask-image:linear-gradient(180deg,white,rgba(255,255,255,0))]">
                            {children}
                        </main>
                    </div>
                </OpsProvider>
            </body>
        </html>
    );
}
