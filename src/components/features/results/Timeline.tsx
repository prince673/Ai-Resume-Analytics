import { Briefcase, GraduationCap, Calendar, MapPin } from "lucide-react"

interface Entry {
    company?: string
    institution?: string
    role?: string
    degree?: string
    duration?: string
    year?: string
    location?: string
}

interface TimelineProps {
    experience: Entry[]
    education: Entry[]
}

export function Timeline({ experience, education }: TimelineProps) {
    return (
        <div className="space-y-8">
            {/* Experience Section */}
            <div>
                <h3 className="flex items-center gap-2 text-lg font-semibold text-slate-900 mb-4">
                    <Briefcase className="h-5 w-5 text-primary" /> Work Experience
                </h3>
                <div className="relative border-l-2 border-slate-200 ml-2.5 space-y-8 pl-6 pb-2">
                    {experience.map((job, idx) => (
                        <div key={idx} className="relative">
                            <span className="absolute -left-[31px] flex h-5 w-5 items-center justify-center rounded-full bg-slate-100 ring-4 ring-white">
                                <div className="h-2 w-2 rounded-full bg-primary" />
                            </span>
                            <div className="flex flex-col sm:flex-row sm:justify-between sm:items-start gap-1">
                                <div>
                                    <h4 className="font-semibold text-slate-900">{job.role}</h4>
                                    <p className="text-sm font-medium text-slate-700">{job.company}</p>
                                </div>
                                <div className="flex flex-col items-start sm:items-end gap-0.5 text-xs text-slate-500">
                                    <span className="flex items-center gap-1"><Calendar className="h-3 w-3" /> {job.duration}</span>
                                    {job.location && <span className="flex items-center gap-1"><MapPin className="h-3 w-3" /> {job.location}</span>}
                                </div>
                            </div>
                        </div>
                    ))}
                </div>
            </div>

            {/* Education Section */}
            <div>
                <h3 className="flex items-center gap-2 text-lg font-semibold text-slate-900 mb-4">
                    <GraduationCap className="h-5 w-5 text-primary" /> Education
                </h3>
                <div className="relative border-l-2 border-slate-200 ml-2.5 space-y-8 pl-6 pb-2">
                    {education.map((edu, idx) => (
                        <div key={idx} className="relative">
                            <span className="absolute -left-[31px] flex h-5 w-5 items-center justify-center rounded-full bg-slate-100 ring-4 ring-white">
                                <div className="h-2 w-2 rounded-full bg-secondary" />
                            </span>
                            <div className="flex flex-col sm:flex-row sm:justify-between sm:items-start gap-1">
                                <div>
                                    <h4 className="font-semibold text-slate-900">{edu.degree}</h4>
                                    <p className="text-sm font-medium text-slate-700">{edu.institution}</p>
                                </div>
                                <div className="flex flex-col items-start sm:items-end gap-0.5 text-xs text-slate-500">
                                    <span className="flex items-center gap-1"><Calendar className="h-3 w-3" /> {edu.duration || edu.year}</span>
                                    {edu.location && <span className="flex items-center gap-1"><MapPin className="h-3 w-3" /> {edu.location}</span>}
                                </div>
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    )
}
