import { FileIcon, X } from "lucide-react"
import { Button } from "@/components/ui/button"

interface FilePreviewProps {
    file: File
    onRemove: () => void
}

export function FilePreview({ file, onRemove }: FilePreviewProps) {
    return (
        <div className="flex items-center justify-between rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
            <div className="flex items-center gap-4">
                <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-blue-50 text-blue-600">
                    <FileIcon className="h-5 w-5" />
                </div>
                <div>
                    <p className="text-sm font-medium text-slate-900">{file.name}</p>
                    <p className="text-xs text-slate-500">
                        {(file.size / 1024 / 1024).toFixed(2)} MB
                    </p>
                </div>
            </div>
            <Button variant="ghost" size="icon" onClick={onRemove} className="text-slate-400 hover:text-red-500">
                <X className="h-5 w-5" />
            </Button>
        </div>
    )
}
