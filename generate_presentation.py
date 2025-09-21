import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

def create_compliedge_presentation():
    # Create presentation object
    prs = Presentation()
    
    # Set slide width and height (16:9 aspect ratio)
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    # Define colors
    primary_color = RGBColor(37, 99, 235)  # Indigo
    secondary_color = RGBColor(14, 165, 233)  # Sky blue
    accent_color = RGBColor(239, 68, 68)  # Red
    dark_color = RGBColor(30, 41, 59)  # Dark slate
    light_color = RGBColor(248, 250, 252)  # Light gray
    
    # Title Slide
    slide_layout = prs.slide_layouts[0]  # Title Slide layout
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "CompliEdge"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.bold = True
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    subtitle.text = "Enterprise-Grade GRC Management System\nGovernance, Risk & Compliance"
    subtitle.text_frame.paragraphs[0].font.size = Pt(20)
    subtitle.text_frame.paragraphs[0].font.color.rgb = dark_color
    
    # Project Overview Slide
    slide_layout = prs.slide_layouts[1]  # Title and Content layout
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Project Overview"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = ("• Comprehensive GRC (Governance, Risk & Compliance) management platform\n"
                   "• Built with Django (Python) backend and Tailwind CSS frontend\n"
                   "• Enterprise-grade security and professional UI/UX\n"
                   "• Role-based access control with 4 user roles\n"
                   "• AI-driven insights for risk prediction and compliance monitoring")
    
    # Features Slide
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Key Features"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = ("• AI-driven Risk Prediction\n"
                   "• Automated Compliance Checks\n"
                   "• Smart Notifications (Email & In-App)\n"
                   "• Interactive Dashboard & Analytics\n"
                   "• Workflow & Collaboration Tools\n"
                   "• Role-based Access Control (RBAC)\n"
                   "• Security Features (2FA, Audit Logs)")
    
    # Architecture Slide
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Technical Architecture"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = ("Backend:\n"
                   "• Django 4.x Framework\n"
                   "• SQLite/PostgreSQL Database\n"
                   "• Django Authentication & Custom RBAC\n\n"
                   "Frontend:\n"
                   "• Tailwind CSS\n"
                   "• Chart.js for Data Visualization\n"
                   "• Responsive Mobile-First Design")
    
    # AI Modules Slide
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "AI Modules"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = ("Risk Prediction:\n"
                   "• Historical data analysis\n"
                   "• Rule-based logic engine\n"
                   "• Risk category identification\n"
                   "• Mitigation recommendations\n\n"
                   "Compliance Checker:\n"
                   "• Automated compliance assessment\n"
                   "• Overdue item detection\n"
                   "• Compliance scoring system")
    
    # RBAC Slide
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Role-Based Access Control"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = ("Admin:\n"
                   "• Full system access\n"
                   "• User management\n"
                   "• System configuration\n\n"
                   "Manager:\n"
                   "• Policy creation/editing\n"
                   "• Risk management\n"
                   "• Team compliance monitoring\n\n"
                   "Auditor & Employee:\n"
                   "• Role-specific permissions\n"
                   "• Read-only or limited access")
    
    # Workflow Slide
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Workflow & Collaboration"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = ("• Multi-step approval processes\n"
                   "• Version control for policies\n"
                   "• Internal commenting system\n"
                   "• Collaboration tools\n"
                   "• Audit trail for all actions\n"
                   "• Notification system for workflow updates")
    
    # Security Features Slide
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Security Features"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = ("• Two-Factor Authentication (2FA)\n"
                   "• Comprehensive Audit Logs\n"
                   "• Role-based Access Control\n"
                   "• Secure Authentication System\n"
                   "• Data Encryption\n"
                   "• Regular Security Updates")
    
    # Dashboard & Analytics Slide
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Dashboard & Analytics"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = ("• Role-specific dashboards\n"
                   "• Real-time charts and visualizations\n"
                   "• Risk trend analysis\n"
                   "• Compliance metrics\n"
                   "• Exportable reports (PDF, Excel)\n"
                   "• Heatmaps for risk visualization")
    
    # Technology Stack Slide
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Technology Stack"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = ("Frontend:\n"
                   "• HTML5, CSS3, JavaScript\n"
                   "• Tailwind CSS Framework\n"
                   "• Chart.js for Data Visualization\n\n"
                   "Backend:\n"
                   "• Python 3.x\n"
                   "• Django 4.x Framework\n"
                   "• SQLite/PostgreSQL Database\n\n"
                   "DevOps:\n"
                   "• Git Version Control\n"
                   "• Responsive Design\n"
                   "• Unit Testing")
    
    # Benefits Slide
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Key Benefits"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = ("• Centralized GRC Management\n"
                   "• Proactive Risk Identification\n"
                   "• Automated Compliance Monitoring\n"
                   "• Improved Decision Making\n"
                   "• Enhanced Collaboration\n"
                   "• Regulatory Compliance\n"
                   "• Cost Reduction\n"
                   "• Scalable Architecture")
    
    # Conclusion Slide
    slide_layout = prs.slide_layouts[1]  # Title and Content layout
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = "Conclusion"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color
    
    content = slide.placeholders[1]
    content.text = ("CompliEdge provides a comprehensive solution for Governance, Risk, and Compliance management\n\n"
                   "• Enterprise-grade security and scalability\n"
                   "• AI-driven insights for proactive risk management\n"
                   "• Automated compliance monitoring and reporting\n"
                   "• Intuitive user interface with role-based access\n"
                   "• Fully documented and tested codebase\n\n"
                   "Ready for deployment in enterprise environments")
    
    # Save the presentation
    prs.save("CompliEdge_Presentation.pptx")
    print("PowerPoint presentation created successfully as 'CompliEdge_Presentation.pptx'")

if __name__ == "__main__":
    create_compliedge_presentation()