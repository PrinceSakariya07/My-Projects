import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def create_element(name):
    return OxmlElement(name)

def build_manual():
    doc = docx.Document()
    
    # Page setup: Letter size with 0.5 in top/bottom, 0.7 in left/right
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11.0)
    section.top_margin = Inches(0.45)
    section.bottom_margin = Inches(0.45)
    section.left_margin = Inches(0.7)
    section.right_margin = Inches(0.7)
    section.header_distance = Inches(0.25)
    section.footer_distance = Inches(0.25)
    section.different_first_page_header_footer = False

    # Setup Running Header: 1 row, 2 cols table
    header = section.header
    # Remove any default empty paragraph in header
    for p in header.paragraphs:
        p.text = ""
    htable = header.add_table(rows=1, cols=2, width=Inches(7.1))
    tblPr = htable._tbl.tblPr
    tblBorders = OxmlElement('w:tblBorders')
    for b_name in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
        b = OxmlElement(f'w:{b_name}')
        b.set(qn('w:val'), 'none')
        tblBorders.append(b)
    tblPr.append(tblBorders)

    c_left = htable.cell(0, 0)
    c_right = htable.cell(0, 1)
    c_left.width = Inches(5.0)
    c_right.width = Inches(2.1)

    p_l = c_left.paragraphs[0]
    p_l.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_l.paragraph_format.space_before = Pt(0)
    p_l.paragraph_format.space_after = Pt(0)
    r_l = p_l.add_run("ITUE203 : WEB DEVELOPMENT FRAMEWORKS")
    r_l.font.name = "Arial"
    r_l.font.size = Pt(9.5)
    r_l.font.bold = True
    r_l.font.highlight_color = WD_COLOR_INDEX.YELLOW

    p_r = c_right.paragraphs[0]
    p_r.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_r.paragraph_format.space_before = Pt(0)
    p_r.paragraph_format.space_after = Pt(0)
    r_r = p_r.add_run("25DIT073")
    r_r.font.name = "Arial"
    r_r.font.size = Pt(9.5)
    r_r.font.bold = True
    r_r.font.highlight_color = WD_COLOR_INDEX.YELLOW

    # Helper functions
    def add_p(text, bold=False, size=11, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6, color=None):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(size)
        run.font.bold = bold
        if color:
            run.font.color.rgb = color
        return p

    def add_img(path, width=Inches(6.2), align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=4):
        if not os.path.exists(path):
            print(f"WARNING: Image not found: {path}")
            return None
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        run = p.add_run()
        run.add_picture(path, width=width)
        return p

    def add_caption(text, space_before=2, space_after=6):
        return add_p(text, bold=True, size=10, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=space_before, space_after=space_after)

    # ==========================================
    # PAGE 1: COVER PAGE
    # ==========================================
    add_p("", space_before=0, space_after=6)
    add_img("extracted_assets/charusat_logo.png", width=Inches(4.4), space_before=0, space_after=18)
    add_p("FACULTY OF TECHNOLOGY AND ENGINEERING", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    add_p("DEVANG PATEL INSTITUTE OF ADVANCE TECHNOLOGY AND RESEARCH", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    add_p("DEPARTMENT OF INFORMATION TECHNOLOGY", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=22)
    
    add_p("A.Y. 2026-27 [ODD]", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=22)
    add_p("LAB MANUAL", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=22)
    add_p("ITUE203: WDF", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=22)
    add_img("extracted_assets/depstar_logo.png", width=Inches(1.9), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 2: PRACTICAL 1
    # ==========================================
    add_p("Practical-1", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=12)
    add_p("Problem Definition :- Initiate the semester-long StudentHub portal by identifying the problem scope, user roles, key modules, navigation flow, and minimum 10 pages.", bold=True, size=11, space_after=10)
    add_p("Screenshot :-", bold=True, size=12, space_after=6)
    add_img("extracted_assets/fig1_sitemap.png", width=Inches(3.3), space_after=4)
    add_caption("Figure 1 Sitemap of Student Portal")
    doc.add_page_break()

    # ==========================================
    # PAGE 3: PRACTICAL 1 WIREFRAMES (FIGURE 2 & 3)
    # ==========================================
    add_img("extracted_assets/fig2_index_wireframe.png", width=Inches(6.2), space_before=4, space_after=2)
    add_caption("Figure 2 Student Hub Portal Index Page Login Credential Page", space_after=10)
    add_img("extracted_assets/fig3_register_wireframe.png", width=Inches(6.2), space_before=4, space_after=2)
    add_caption("Figure 3 Register Page if Student arrive first time on website")
    doc.add_page_break()

    # ==========================================
    # PAGE 4: PRACTICAL 1 WIREFRAMES (FIGURE 4 & 5)
    # ==========================================
    add_img("extracted_assets/fig4_login_wireframe.png", width=Inches(6.2), space_before=4, space_after=2)
    add_caption("Figure 4 If Already a student then Login", space_after=10)
    add_img("extracted_assets/fig5_feedback_wireframe.png", width=Inches(5.9), space_before=4, space_after=2)
    add_caption("Figure 5 Feed Back Form")
    doc.add_page_break()

    # ==========================================
    # PAGE 5: PRACTICAL 1 WIREFRAME (FIGURE 6)
    # ==========================================
    add_img("extracted_assets/fig6_courses_wireframe.png", width=Inches(5.9), space_before=10, space_after=4)
    add_caption("Figure 6 Show Student pursuing Courses")
    doc.add_page_break()

    # ==========================================
    # PAGE 6: PRACTICAL 2 (HTML5 SKELETONS)
    # ==========================================
    add_p("Practical 2: Semantic HTML5 Pages with Accessibility-Ready Structure", bold=True, size=15, space_before=4, space_after=8)
    add_p("Problem Definition-Develop static HTML5 skeletons for at least 10 StudentHub pages such as Home, About, Register, Login, Dashboard, Events, Profile, Contact, Admin, FAQ, and Feedback. Use semantic tags and accessibility-friendly structure.", bold=True, size=11, space_after=8)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("my_website_screenshots/skeleton_home.png", width=Inches(4.4), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 7: PRACTICAL 2 CONTINUED (ABOUT & EVENTS SKELETONS)
    # ==========================================
    add_img("my_website_screenshots/skeleton_about.png", width=Inches(5.4), space_before=4, space_after=12)
    add_img("my_website_screenshots/skeleton_events.png", width=Inches(5.4), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 8: PRACTICAL 2 CONTINUED (FEEDBACK & FAQ SKELETONS)
    # ==========================================
    add_img("my_website_screenshots/skeleton_feedback.png", width=Inches(5.0), space_before=4, space_after=12)
    add_img("my_website_screenshots/skeleton_faq.png", width=Inches(5.0), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 9: PRACTICAL 2 CONTINUED (REGISTER SKELETON)
    # ==========================================
    add_img("my_website_screenshots/skeleton_register.png", width=Inches(5.2), space_before=10, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 10: PRACTICAL 3 (RESPONSIVE LAYOUTS)
    # ==========================================
    add_p("Practical 3", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Design responsive layouts for Home, About, Registration, Dashboard, and Events pages using CSS Grid and Flexbox. Optional to use CSS framework such as Bootstrap or Tailwind. Ensure mobile-first responsiveness.", bold=True, size=11, space_after=8)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("my_website_screenshots/p3_login.png", width=Inches(6.2), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 11: PRACTICAL 3 CONTINUED (HOME & PROFILE)
    # ==========================================
    add_img("my_website_screenshots/p3_home.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("my_website_screenshots/p3_profile.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 12: PRACTICAL 3 CONTINUED (DASHBOARD & COURSES)
    # ==========================================
    add_img("my_website_screenshots/p3_dashboard.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("my_website_screenshots/p3_courses.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 13: PRACTICAL 3 CONTINUED (EXAM & FEEDBACK)
    # ==========================================
    add_img("my_website_screenshots/p3_exam.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("my_website_screenshots/p3_feedback.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 14: PRACTICAL 3 CONTINUED (ABOUT US)
    # ==========================================
    add_img("my_website_screenshots/p3_about.png", width=Inches(6.2), space_before=8, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 15: PRACTICAL 4 (DYNAMIC UI COMPONENTS)
    # ==========================================
    add_p("Practical 4", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Add dynamic UI components such as collapsible FAQ, modal popup, image/content slider, notification banner, hamburger menu, and light/dark theme switcher using JavaScript.", bold=True, size=11, space_after=8)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("my_website_screenshots/p4_banner_slider.png", width=Inches(6.2), space_after=8)
    add_img("my_website_screenshots/p4_faq.png", width=Inches(6.2), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 16: PRACTICAL 5 (REGISTRATION VALIDATION)
    # ==========================================
    add_p("Practical 5", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Create a student registration form with HTML5 input types and JavaScript validation for name, email, mobile number, password, confirm password, course, year, gender, and terms acceptance. Use Regular Expression for validations.", bold=True, size=11, space_after=8)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("my_website_screenshots/p5_register_initial.png", width=Inches(6.2), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 17: PRACTICAL 5 CONTINUED
    # ==========================================
    add_img("my_website_screenshots/p5_register_validation.png", width=Inches(6.2), space_before=10, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 18: PRACTICAL 6 (FETCH API EXTERNAL JSON)
    # ==========================================
    add_p("Practical 6", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Display event lists, student profiles, notices, or FAQs from external JSON files using Fetch API. Implement dynamic rendering, search, filter, sorting, and pagination.", bold=True, size=11, space_after=8)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("extracted_assets/page_18_shot_1.png", width=Inches(6.2), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 19: PRACTICAL 6 CONTINUED
    # ==========================================
    add_img("extracted_assets/page_19_shot_1.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("extracted_assets/page_19_shot_2.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 20: PRACTICAL 7 (PHP FORM PROCESSING)
    # ==========================================
    add_p("Practical 7", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Process submitted registration/contact form data using PHP. Validate and sanitize inputs on the server side and store records in CSV or JSON file format. Display success/error messages.", bold=True, size=11, space_after=6)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_p("Different users are having their personal different data which is hidden from other users.", size=11, space_after=6)
    add_img("extracted_assets/page_20_shot_1.png", width=Inches(6.0), space_after=8)
    add_img("extracted_assets/page_20_shot_2.png", width=Inches(6.0), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 21: PRACTICAL 7 CONTINUED
    # ==========================================
    add_img("extracted_assets/page_21_shot_1.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("extracted_assets/page_21_shot_2.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 22: PRACTICAL 7 CONTINUED (REGISTRATIONS.JSON)
    # ==========================================
    add_img("extracted_assets/page_22_shot_1.png", width=Inches(6.2), space_before=8, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 23: PRACTICAL 8 (MYSQL DATABASE DESIGN)
    # ==========================================
    add_p("Practical 8", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Design the database for StudentHub with students, events and registrations. Create PHP database connection using MYSQL statements.", bold=True, size=11, space_after=8)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("extracted_assets/page_23_shot_1.png", width=Inches(5.7), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 24: PRACTICAL 9 (MYSQLI USER REGISTRATION)
    # ==========================================
    add_p("Practical 9", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Implement secure user registration by inserting user details into MySQL using MYSQLi. Validate input on frontend and backend, check duplicate email/username, hash passwords using password_hash(), and display appropriate messages.", bold=True, size=11, space_after=6)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("extracted_assets/page_24_shot_1.png", width=Inches(6.2), space_after=6)
    add_p("If user is already registered then the output is as shown below :-", size=11, space_after=4)
    add_img("extracted_assets/page_24_shot_2.png", width=Inches(6.2), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 25: PRACTICAL 9 CONTINUED
    # ==========================================
    add_img("extracted_assets/page_25_shot_1.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("extracted_assets/page_25_shot_2.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 26: PRACTICAL 10 (PHP SESSIONS & SECURITY)
    # ==========================================
    add_p("Practical 10", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Develop secure login and logout functionality using PHP sessions. Verify password using password_verify(), regenerate session ID after login, restrict dashboard access, implement role-based redirection, session timeout, and optional secure remember-me token.", bold=True, size=11, space_after=6)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_p("• Password_verify() :-", bold=True, size=11, space_after=2)
    add_img("extracted_assets/page_26_shot_1.png", width=Inches(5.7), space_after=6)
    add_p("• Session Timeout :-", bold=True, size=11, space_after=2)
    add_img("extracted_assets/page_26_shot_2.png", width=Inches(5.7), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 27: PRACTICAL 11 (STUDENT MANAGEMENT CRUD)
    # ==========================================
    add_p("Practical 11", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Create a student management module to add, view, edit, delete, search and filter student records. All database operations must use MYSQLi statements and clear success/failure messages.", bold=True, size=11, space_after=8)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("extracted_assets/page_27_shot_1.png", width=Inches(6.2), space_after=8)
    add_img("extracted_assets/page_27_shot_2.png", width=Inches(6.2), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 28: PRACTICAL 12 (EVENT MANAGEMENT CRUD)
    # ==========================================
    add_p("Practical 12", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Develop event management functionality for admin users. Admin can add, view, update, delete, and upload event posters with file type and file size validation.", bold=True, size=11, space_after=8)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("extracted_assets/page_28_shot_1.png", width=Inches(6.2), space_after=8)
    add_img("extracted_assets/page_28_shot_2.png", width=Inches(6.2), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 29: PRACTICAL 13 (PHP JSON API ENDPOINTS)
    # ==========================================
    add_p("Practical 13", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Create simple PHP JSON API endpoints for events or students and consume them using Fetch API. Perform list, add, update, and delete operations asynchronously without full page reload.", bold=True, size=11, space_after=6)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("extracted_assets/page_29_shot_1.png", width=Inches(6.1), space_after=6)
    add_p("Temp Fest added in the database :", bold=True, size=11, space_after=2)
    add_img("extracted_assets/page_29_shot_2.png", width=Inches(6.1), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 30: PRACTICAL 13 CONTINUED
    # ==========================================
    add_p("Updating the Temp Fest :", bold=True, size=11, space_before=4, space_after=2)
    add_img("extracted_assets/page_30_shot_1.png", width=Inches(6.2), space_after=8)
    add_p("Updated asynchronously without full page reload :", bold=True, size=11, space_after=2)
    add_img("extracted_assets/page_30_shot_2.png", width=Inches(6.2), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 31: PRACTICAL 13 CONTINUED
    # ==========================================
    add_p("Deleting Temp Fest successfully with confirming the deletion :", bold=True, size=11, space_before=4, space_after=2)
    add_img("extracted_assets/page_31_shot_1.png", width=Inches(6.2), space_after=8)
    add_p("Successfully deleted Temp Fest :", bold=True, size=11, space_after=2)
    add_img("extracted_assets/page_31_shot_2.png", width=Inches(6.2), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 32: PRACTICAL 14 (ADMIN DASHBOARD STATS)
    # ==========================================
    add_p("Practical 14", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Develop an admin dashboard that displays user statistics, student count, event count and latest registrations. Restrict access to admin users only and show dynamic menu options based on role.", bold=True, size=11, space_after=8)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("extracted_assets/page_32_shot_1.png", width=Inches(5.5), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 33: PRACTICAL 15 (INTEGRATION - LOGIN)
    # ==========================================
    add_p("Practical 15", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_p("Problem Definition - Integrate all modules into a single deployable StudentHub portal. Verify navigation, responsiveness, authentication, database operations, security checks, AJAX functionality, and documentation. Deploy locally using XAMPP/Apache virtual host and submit GitHub repository.", bold=True, size=11, space_after=8)
    add_p("Screenshot :-", bold=True, size=12, space_after=4)
    add_img("my_website_screenshots/p3_login.png", width=Inches(6.2), space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 34: PRACTICAL 15 CONTINUED (REGISTER & HOME)
    # ==========================================
    add_img("my_website_screenshots/p5_register_validation.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("my_website_screenshots/p3_home.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 35: PRACTICAL 15 CONTINUED (PROFILE & COURSES)
    # ==========================================
    add_img("my_website_screenshots/p3_profile.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("my_website_screenshots/p3_courses.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 36: PRACTICAL 15 CONTINUED (DASHBOARD & EVENTS)
    # ==========================================
    add_img("my_website_screenshots/p3_dashboard.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("my_website_screenshots/p3_events.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 37: PRACTICAL 15 CONTINUED (RESULTS & VISUAL RESULT)
    # ==========================================
    add_img("extracted_assets/page_37_shot_1.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("extracted_assets/page_37_shot_2.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 38: PRACTICAL 15 CONTINUED (FEEDBACK & DATA VIEW)
    # ==========================================
    add_img("my_website_screenshots/p3_feedback.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("extracted_assets/page_38_shot_2.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 39: PRACTICAL 15 CONTINUED (ABOUT US & ADMIN DASHBOARD)
    # ==========================================
    add_img("my_website_screenshots/p3_about.png", width=Inches(6.2), space_before=4, space_after=8)
    add_p("Admin Dashboard :-", bold=True, size=12, space_after=4)
    add_img("my_website_screenshots/p3_admin.png", width=Inches(6.2), space_before=2, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 40: PRACTICAL 15 CONTINUED (STUDENT & EVENT MANAGEMENT)
    # ==========================================
    add_img("extracted_assets/page_40_shot_1.png", width=Inches(6.2), space_before=4, space_after=8)
    add_img("extracted_assets/page_40_shot_2.png", width=Inches(6.2), space_before=4, space_after=0)
    doc.add_page_break()

    # ==========================================
    # PAGE 41: PRACTICAL 15 CONTINUED (GITHUB REPO)
    # ==========================================
    p_gh = doc.add_paragraph()
    p_gh.paragraph_format.space_before = Pt(8)
    p_gh.paragraph_format.space_after = Pt(10)
    r_gh_lbl = p_gh.add_run("Github Link :- ")
    r_gh_lbl.font.name = "Arial"
    r_gh_lbl.font.size = Pt(13)
    r_gh_lbl.font.bold = True
    
    r_gh_url = p_gh.add_run("https://github.com/PrinceSakariya07/Student-Hub")
    r_gh_url.font.name = "Arial"
    r_gh_url.font.size = Pt(13)
    r_gh_url.font.bold = True
    r_gh_url.font.underline = True
    r_gh_url.font.color.rgb = RGBColor(0, 102, 204)

    add_img("extracted_assets/prince_page_41_shot.png", width=Inches(6.2), space_after=0)

    # Save documents
    out_name1 = "ITUE203_WDF_25DIT073_PRINCE_SAKARIYA.docx"
    out_name2 = "25DIT073.docx"
    doc.save(out_name1)
    doc.save(out_name2)
    print(f"Generated {out_name1} and {out_name2} successfully!")

if __name__ == "__main__":
    build_manual()
