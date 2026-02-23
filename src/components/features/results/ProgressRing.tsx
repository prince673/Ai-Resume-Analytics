"use client"

import { motion } from "framer-motion"

interface ProgressRingProps {
    score: number
    size?: number
    strokeWidth?: number
    label?: string
}

export function ProgressRing({
    score,
    size = 120,
    strokeWidth = 8,
    label = "Score",
}: ProgressRingProps) {
    const radius = (size - strokeWidth) / 2
    const circumference = radius * 2 * Math.PI
    const offset = circumference - (score / 100) * circumference

    const getColor = (score: number) => {
        if (score >= 80) return "text-success"
        if (score >= 50) return "text-warning"
        return "text-danger"
    }

    return (
        <div className="relative flex flex-col items-center justify-center">
            <div className="relative" style={{ width: size, height: size }}>
                {/* Background Circle */}
                <svg className="h-full w-full -rotate-90 transform">
                    <circle
                        className="text-slate-200"
                        strokeWidth={strokeWidth}
                        stroke="currentColor"
                        fill="transparent"
                        r={radius}
                        cx={size / 2}
                        cy={size / 2}
                    />
                    {/* Progress Circle */}
                    <motion.circle
                        className={getColor(score)}
                        strokeWidth={strokeWidth}
                        strokeDasharray={circumference}
                        strokeDashoffset={offset}
                        strokeLinecap="round"
                        stroke="currentColor"
                        fill="transparent"
                        r={radius}
                        cx={size / 2}
                        cy={size / 2}
                        initial={{ strokeDashoffset: circumference }}
                        animate={{ strokeDashoffset: offset }}
                        transition={{ duration: 1.5, ease: "easeOut" }}
                    />
                </svg>
                <div className="absolute inset-0 flex flex-col items-center justify-center">
                    <motion.span
                        className="text-3xl font-bold text-slate-900"
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        transition={{ delay: 0.5 }}
                    >
                        {score}
                    </motion.span>
                </div>
            </div>
            {label && <span className="mt-2 text-sm font-medium text-slate-500">{label}</span>}
        </div>
    )
}
