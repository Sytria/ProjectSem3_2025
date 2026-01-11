import datetime
from config import Config

class Reporter:
    def __init__(self):
        self.config = Config()
    
    def generate_report(self, stats=None, model_results=None):
    
        report = f"""
**Generate Time**: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}
        
        if stats:
            report += f"""
- Sample count: {stats.get('count', 'N/A')}
- Average Moisture: {stats.get('mean_moisture', 'N/A'):.1f}%
- Average Temperature: {stats.get('mean_temp', 'N/A'):.1f}°C"""
        
        report += """
        
        if model_results:
            report += f"""
- Linear MSE: {model_results.get('linear_mse', 'N/A'):.6f}
- LSTM Loss: {model_results.get('lstm_loss', 'N/A'):.6f}"""
        
        report += """


        report_path = self.config.get_root() / "reports" / "project_report.md"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"Save Report: {report_path}")
        return report 
