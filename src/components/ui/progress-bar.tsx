import * as React from "react"


interface ProgressBarProps extends React.HTMLAttributes<HTMLDivElement> {
    value: number
    max?: number
    label?: string
    showValue?: boolean
}

export function ProgressBar({
    value,
    max = 100,
    label,
    showValue = false,
    className,
    ...props
}: ProgressBarProps) {
    const percentage = Math.min(Math.max((value / max) * 100, 0), 100)

    return (
        <div className={className} {...props}>
            {(label || showValue) && (
                <div className="mb-1 flex justify-between text-sm">
                    {label && <span className="font-medium text-slate-700">{label}</span>}
                    {showValue && <span className="text-slate-500">{percentage.toFixed(0)}%</span>}
                </div>
            )}
            <div className="h-2.5 w-full overflow-hidden rounded-full bg-slate-100">
                <div
                    className="h-full bg-primary transition-all duration-500 ease-out"
                    style={{ width: `${percentage}%` }}
                />
            </div>
        </div>
    )
}
