from typing import List, Dict, Any
import pandas as pd
import io

class ReportService:
    @staticmethod
    def generate_csv_report(resumes_data: List[Dict[str, Any]]) -> str:
        """Generate CSV string from resume data."""
        if not resumes_data:
            return ""
            
        df = pd.DataFrame(resumes_data)
        return df.to_csv(index=False)
