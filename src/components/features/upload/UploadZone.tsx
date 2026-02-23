"use client"

import { useCallback } from "react"
import { useDropzone, type FileRejection } from "react-dropzone"
import { UploadCloud, FileType, AlertCircle } from "lucide-react"
import { cn } from "@/lib/utils"
import { toast } from "react-hot-toast"

interface UploadZoneProps {
    onFileSelect: (file: File) => void
}

export function UploadZone({ onFileSelect }: UploadZoneProps) {
    const onDrop = useCallback(
        (acceptedFiles: File[], fileRejections: FileRejection[]) => {
            if (fileRejections.length > 0) {
                toast.error("Invalid file type or size. Please upload a PDF, DOCX, or Image under 10MB.")
                return
            }

            if (acceptedFiles.length > 0) {
                onFileSelect(acceptedFiles[0])
            }
        },
        [onFileSelect]
    )

    const { getRootProps, getInputProps, isDragActive, isDragReject } = useDropzone({
        onDrop,
        accept: {
            "application/pdf": [".pdf"],
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document": [".docx"],
            "image/png": [".png"],
            "image/jpeg": [".jpg", ".jpeg"],
        },
        maxSize: 10 * 1024 * 1024, // 10MB
        multiple: false,
    })

    return (
        <div
            {...getRootProps()}
            className={cn(
                "relative flex flex-col items-center justify-center rounded-3xl border-2 border-dashed border-slate-300 bg-slate-50 px-6 py-16 text-center transition-all duration-300 hover:bg-slate-100 cursor-pointer",
                isDragActive && "border-primary bg-blue-50/50 scale-[1.01]",
                isDragReject && "border-danger bg-red-50/50",
                "h-[400px]"
            )}
        >
            <input {...getInputProps()} />
            <div className="mb-6 flex h-20 w-20 items-center justify-center rounded-2xl bg-white shadow-sm ring-1 ring-slate-900/5">
                {isDragReject ? (
                    <AlertCircle className="h-10 w-10 text-danger" />
                ) : (
                    <UploadCloud className={cn("h-10 w-10 text-primary", isDragActive && "animate-bounce")} />
                )}
            </div>

            <h3 className="mb-2 text-xl font-bold text-slate-900">
                {isDragActive
                    ? isDragReject
                        ? "File type not supported"
                        : "Drop your resume here"
                    : "Click or drag to upload resume"}
            </h3>

            <p className="mb-6 max-w-sm text-sm text-slate-500">
                PDF, DOCX, PNG or JPG (max. 10MB).
                <br />
                We&apos;ll analyze it instantly.
            </p>

            <div className="flex gap-4">
                <div className="flex items-center gap-2 rounded-full border border-slate-200 bg-white px-3 py-1 text-xs font-medium text-slate-600 shadow-sm">
                    <FileType className="h-3 w-3" /> PDF
                </div>
                <div className="flex items-center gap-2 rounded-full border border-slate-200 bg-white px-3 py-1 text-xs font-medium text-slate-600 shadow-sm">
                    <FileType className="h-3 w-3" /> DOCX
                </div>
                <div className="flex items-center gap-2 rounded-full border border-slate-200 bg-white px-3 py-1 text-xs font-medium text-slate-600 shadow-sm">
                    <FileType className="h-3 w-3" /> Images
                </div>
            </div>
        </div>
    )
}
