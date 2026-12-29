from app.services.llm_service import generate_answer

answer = generate_answer(
    question="""
            Consider an employee who has completed eight months of
            continuous employment and is a permanent employee.
            
            The employee currently has a monthly performance score of
            72, after scoring 70 in the previous month.
            
            They want to work remotely for four days per week next month
            because of a family emergency.
            
            They also have five unused annual leave days carried forward
            from the previous year, and they want to take those days
            during the same month.
            
            Analyze the employee's situation using the policy.
            
            Explain:
            
            1. Whether the employee is eligible for regular remote work.
            2. Whether the employee can work remotely four days per week.
            3. Whether the family emergency exception can allow additional
               remote work days.
            4. Whether the employee's performance scores affect their
               remote work privileges.
            5. Whether the five carried-forward leave days are still valid.
            6. What approval procedures must be followed.
            7. What additional information, if any, is missing to determine
               the final outcome.
            
            Distinguish between what the policy explicitly permits and
            what requires management approval.
            """,
    context=[
        """
            DOCUMENT: Employee Remote Work and Leave Policy
            COMPANY: TechNova Solutions
            POLICY VERSION: 2.1
            EFFECTIVE DATE: 1 January 2026
        
            SECTION 1: REMOTE WORK ELIGIBILITY
        
            Employees who have completed at least six months of continuous
            employment are eligible to apply for remote work.
        
            Employees with less than six months of employment must work
            from the office unless they receive written approval from
            their department head.
        
            Permanent employees can work remotely for up to three days
            per week.
        
            Contract employees can work remotely for a maximum of two
            days per week, subject to project requirements.
        
            Interns are not automatically eligible for remote work.
            Exceptions require approval from both the HR department
            and the reporting manager.
        
            SECTION 2: REMOTE WORK APPROVAL PROCESS
        
            Employees must submit a remote work request through the
            employee portal at least five working days before the
            requested start date.
        
            The reporting manager must review the request within
            two working days.
        
            HR must provide the final decision within three working
            days after receiving the manager's recommendation.
        
            Employees cannot begin remote work until written approval
            is received from HR.
        
            SECTION 3: ATTENDANCE REQUIREMENTS
        
            Employees working remotely must log in using the company's
            attendance management system.
        
            The standard working hours are 9:30 AM to 6:30 PM.
        
            Employees must remain available during core collaboration
            hours, which are 11:00 AM to 4:00 PM.
        
            Employees must inform their reporting manager at least
            one hour before their shift if they expect to be unavailable.
        
            Failure to maintain attendance records for three or more
            working days in a month may result in remote work privileges
            being suspended.
        
            SECTION 4: ANNUAL LEAVE
        
            Employees receive 18 days of annual leave per calendar year.
        
            Annual leave is credited at the beginning of every quarter
            in four equal installments.
        
            Employees may carry forward a maximum of six unused annual
            leave days to the next calendar year.
        
            Carried-forward leave must be used before 31 March.
            Any remaining carried-forward leave expires automatically.
        
            Employees must submit annual leave requests at least
            seven calendar days before the intended leave date.
        
            SECTION 5: SICK LEAVE
        
            Employees receive 10 sick leave days per calendar year.
        
            A medical certificate is mandatory when sick leave exceeds
            two consecutive working days.
        
            In case of emergency hospitalization, employees must notify
            HR as soon as reasonably possible.
        
            Sick leave cannot be converted into annual leave or encashed.
        
            SECTION 6: PERFORMANCE AND REMOTE WORK
        
            Employees must maintain a monthly performance score of
            at least 75 out of 100 to retain remote work privileges.
        
            Employees scoring below 75 for two consecutive months
            will have their remote work privileges reviewed.
        
            Employees scoring below 60 in any single month may have
            their remote work privileges suspended immediately,
            subject to management review.
        
            SECTION 7: EQUIPMENT AND SECURITY
        
            The company provides eligible remote employees with a
            company laptop and a monthly internet allowance of INR 1,000.
        
            Employees must use the company VPN when accessing internal
            company systems.
        
            Company documents must not be stored on personal cloud
            storage services.
        
            Any suspected security incident must be reported to the
            IT security team within one hour of discovery.
        
            SECTION 8: EXCEPTIONS
        
            Employees experiencing temporary medical or family
            emergencies may request additional remote work days.
        
            Such requests require approval from the department head
            and HR.
        
            Emergency approval does not permanently change the
            employee's remote work eligibility.
        
            SECTION 9: POLICY REVIEW
        
            HR reviews this policy every six months.
        
            The company reserves the right to modify remote work
            eligibility based on business requirements.
            """
    ]
)

print("GEMINI RESPONSE:")
print(answer)
