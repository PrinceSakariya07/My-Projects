/**
 * StudentHub Portal - Registration Form Validation (Practical 5)
 * Comprehensive Client-Side Validation using Regular Expressions
 * Features:
 * - Real-time validation on keyup, input & blur
 * - Password strength meter (Weak / Medium / Strong)
 * - Confirm password equality check
 * - Mobile number 10-digit validation
 * - Clear UX error messages displayed next to relevant fields
 */

document.addEventListener('DOMContentLoaded', () => {
    const registerForm = document.getElementById('registrationForm');
    if (!registerForm) return;

    // Fields
    const fullNameInput = document.getElementById('fullName');
    const studentIdInput = document.getElementById('studentId');
    const emailInput = document.getElementById('email');
    const mobileInput = document.getElementById('mobile');
    const passwordInput = document.getElementById('password');
    const confirmPasswordInput = document.getElementById('confirmPassword');
    const courseSelect = document.getElementById('course');
    const yearSelect = document.getElementById('academicYear');
    const termsCheckbox = document.getElementById('termsAccept');
    
    // Password Strength UI
    const strengthBar = document.getElementById('passwordStrengthBar');
    const strengthText = document.getElementById('passwordStrengthText');

    // Regular Expressions
    const REGEX = {
        name: /^[a-zA-Z\s]{3,50}$/,
        studentId: /^[a-zA-Z0-9]{3,15}$/,
        email: /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/,
        mobile: /^[6-9]\d{9}$/,
        password: /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$/
    };

    // Helper functions
    function setError(input, message) {
        const formGroup = input.closest('.form-group');
        if (!formGroup) return;
        formGroup.classList.remove('has-success');
        formGroup.classList.add('has-error');
        const errorFeedback = formGroup.querySelector('.error-feedback');
        if (errorFeedback) {
            errorFeedback.innerHTML = `<i class="fa-solid fa-circle-exclamation"></i> ${message}`;
            errorFeedback.style.display = 'flex';
        }
    }

    function setSuccess(input) {
        const formGroup = input.closest('.form-group');
        if (!formGroup) return;
        formGroup.classList.remove('has-error');
        formGroup.classList.add('has-success');
        const errorFeedback = formGroup.querySelector('.error-feedback');
        if (errorFeedback) {
            errorFeedback.style.display = 'none';
        }
    }

    // 1. Full Name Validation
    function validateFullName() {
        if (!fullNameInput) return true;
        const val = fullNameInput.value.trim();
        if (val === '') {
            setError(fullNameInput, 'Full Name is required');
            return false;
        }
        if (!REGEX.name.test(val)) {
            setError(fullNameInput, 'Name must be at least 3 alphabetic characters');
            return false;
        }
        setSuccess(fullNameInput);
        return true;
    }

    // 2. Student ID Validation
    function validateStudentId() {
        if (!studentIdInput) return true;
        const val = studentIdInput.value.trim();
        if (val === '') {
            setError(studentIdInput, 'Student ID / Roll No is required');
            return false;
        }
        if (!REGEX.studentId.test(val)) {
            setError(studentIdInput, 'Student ID must be alphanumeric (min 3 chars)');
            return false;
        }
        setSuccess(studentIdInput);
        return true;
    }

    // 3. Email Validation
    function validateEmail() {
        if (!emailInput) return true;
        const val = emailInput.value.trim();
        if (val === '') {
            setError(emailInput, 'Email address is required');
            return false;
        }
        if (!REGEX.email.test(val)) {
            setError(emailInput, 'Please enter a valid email (e.g. student@charusat.edu.in)');
            return false;
        }
        setSuccess(emailInput);
        return true;
    }

    // 4. Mobile Number Validation
    function validateMobile() {
        if (!mobileInput) return true;
        const val = mobileInput.value.trim();
        if (val === '') {
            setError(mobileInput, 'Mobile number is required');
            return false;
        }
        if (!REGEX.mobile.test(val)) {
            setError(mobileInput, 'Enter a valid 10-digit mobile number starting with 6-9');
            return false;
        }
        setSuccess(mobileInput);
        return true;
    }

    // 5. Password Validation & Strength Meter
    function calculatePasswordStrength(pass) {
        let score = 0;
        if (!pass) return 0;
        if (pass.length >= 8) score++;
        if (/[A-Z]/.test(pass)) score++;
        if (/[a-z]/.test(pass)) score++;
        if (/\d/.test(pass)) score++;
        if (/[@$!%*?&]/.test(pass)) score++;
        return score;
    }

    function validatePassword() {
        if (!passwordInput) return true;
        const val = passwordInput.value;
        const score = calculatePasswordStrength(val);

        // Update strength bar UI
        if (strengthBar && strengthText) {
            strengthBar.className = 'strength-bar';
            if (val.length === 0) {
                strengthBar.style.width = '0%';
                strengthText.textContent = 'Strength';
                strengthText.style.color = 'var(--text-muted)';
            } else if (score <= 2) {
                strengthBar.classList.add('weak');
                strengthText.textContent = 'Weak';
                strengthText.style.color = 'var(--danger)';
            } else if (score <= 4) {
                strengthBar.classList.add('medium');
                strengthText.textContent = 'Medium';
                strengthText.style.color = 'var(--warning)';
            } else {
                strengthBar.classList.add('strong');
                strengthText.textContent = 'Strong';
                strengthText.style.color = 'var(--success)';
            }
        }

        if (val === '') {
            setError(passwordInput, 'Password is required');
            return false;
        }
        if (val.length < 8) {
            setError(passwordInput, 'Password must be at least 8 characters long');
            return false;
        }
        if (score < 3) {
            setError(passwordInput, 'Include uppercase, lowercase, numbers & special symbols');
            return false;
        }
        setSuccess(passwordInput);
        return true;
    }

    // 6. Confirm Password Validation
    function validateConfirmPassword() {
        if (!confirmPasswordInput || !passwordInput) return true;
        const pass = passwordInput.value;
        const confirmPass = confirmPasswordInput.value;

        if (confirmPass === '') {
            setError(confirmPasswordInput, 'Please confirm your password');
            return false;
        }
        if (pass !== confirmPass) {
            setError(confirmPasswordInput, 'Passwords do not match');
            return false;
        }
        setSuccess(confirmPasswordInput);
        return true;
    }

    // 7. Course Select Validation
    function validateCourse() {
        if (!courseSelect) return true;
        if (courseSelect.value === '' || courseSelect.value === 'default') {
            setError(courseSelect, 'Please select your department / course');
            return false;
        }
        setSuccess(courseSelect);
        return true;
    }

    // 8. Academic Year Validation
    function validateYear() {
        if (!yearSelect) return true;
        if (yearSelect.value === '' || yearSelect.value === 'default') {
            setError(yearSelect, 'Please select your current year');
            return false;
        }
        setSuccess(yearSelect);
        return true;
    }

    // 9. Gender Radio Validation
    function validateGender() {
        const genderRadios = document.querySelectorAll('input[name="gender"]');
        if (genderRadios.length === 0) return true;
        const isChecked = Array.from(genderRadios).some(r => r.checked);
        const groupElem = document.getElementById('genderFormGroup');
        if (!isChecked) {
            if (groupElem) {
                groupElem.classList.add('has-error');
                const err = groupElem.querySelector('.error-feedback');
                if (err) {
                    err.innerHTML = `<i class="fa-solid fa-circle-exclamation"></i> Please select your gender`;
                    err.style.display = 'flex';
                }
            }
            return false;
        } else {
            if (groupElem) {
                groupElem.classList.remove('has-error');
                const err = groupElem.querySelector('.error-feedback');
                if (err) err.style.display = 'none';
            }
            return true;
        }
    }

    // 10. Terms Acceptance Validation
    function validateTerms() {
        if (!termsCheckbox) return true;
        const groupElem = termsCheckbox.closest('.form-group');
        if (!termsCheckbox.checked) {
            if (groupElem) {
                groupElem.classList.add('has-error');
                const err = groupElem.querySelector('.error-feedback');
                if (err) {
                    err.innerHTML = `<i class="fa-solid fa-circle-exclamation"></i> You must accept the terms and conditions`;
                    err.style.display = 'flex';
                }
            }
            return false;
        } else {
            if (groupElem) {
                groupElem.classList.remove('has-error');
                const err = groupElem.querySelector('.error-feedback');
                if (err) err.style.display = 'none';
            }
            return true;
        }
    }

    // Attach Event Listeners for Real-time validation (Practical 5 Extension)
    if (fullNameInput) {
        fullNameInput.addEventListener('input', validateFullName);
        fullNameInput.addEventListener('blur', validateFullName);
    }
    if (studentIdInput) {
        studentIdInput.addEventListener('input', validateStudentId);
        studentIdInput.addEventListener('blur', validateStudentId);
    }
    if (emailInput) {
        emailInput.addEventListener('input', validateEmail);
        emailInput.addEventListener('blur', validateEmail);
    }
    if (mobileInput) {
        mobileInput.addEventListener('input', validateMobile);
        mobileInput.addEventListener('blur', validateMobile);
    }
    if (passwordInput) {
        passwordInput.addEventListener('input', () => {
            validatePassword();
            if (confirmPasswordInput && confirmPasswordInput.value) {
                validateConfirmPassword();
            }
        });
        passwordInput.addEventListener('blur', validatePassword);
    }
    if (confirmPasswordInput) {
        confirmPasswordInput.addEventListener('input', validateConfirmPassword);
        confirmPasswordInput.addEventListener('blur', validateConfirmPassword);
    }
    if (courseSelect) {
        courseSelect.addEventListener('change', validateCourse);
    }
    if (yearSelect) {
        yearSelect.addEventListener('change', validateYear);
    }
    document.querySelectorAll('input[name="gender"]').forEach(r => {
        r.addEventListener('change', validateGender);
    });
    if (termsCheckbox) {
        termsCheckbox.addEventListener('change', validateTerms);
    }

    // Form Submission Handler
    registerForm.addEventListener('submit', (e) => {
        e.preventDefault();

        const isNameValid = validateFullName();
        const isIdValid = validateStudentId();
        const isEmailValid = validateEmail();
        const isMobileValid = validateMobile();
        const isPassValid = validatePassword();
        const isConfirmValid = validateConfirmPassword();
        const isCourseValid = validateCourse();
        const isYearValid = validateYear();
        const isGenderValid = validateGender();
        const isTermsValid = validateTerms();

        const isFormValid = isNameValid && isIdValid && isEmailValid && isMobileValid &&
                            isPassValid && isConfirmValid && isCourseValid && isYearValid &&
                            isGenderValid && isTermsValid;

        if (isFormValid) {
            // Show Success Notification / Modal
            const successModal = document.getElementById('modalOverlay');
            if (successModal) {
                const titleElem = document.getElementById('modalTitle');
                const bodyElem = document.getElementById('modalBody');
                if (titleElem) titleElem.textContent = 'Registration Successful!';
                if (bodyElem) {
                    bodyElem.innerHTML = `
                        <div style="text-align: center; padding: 15px 0;">
                            <i class="fa-solid fa-circle-check" style="font-size: 3.5rem; color: var(--success); margin-bottom: 15px;"></i>
                            <h3 style="color: var(--text-heading); margin-bottom: 8px;">Welcome aboard, ${fullNameInput.value}!</h3>
                            <p style="color: var(--text-secondary);">Your student registration was validated successfully with all Practical 5 requirements met.</p>
                            <p style="margin-top: 15px; font-size: 0.9rem;"><strong>Student ID:</strong> ${studentIdInput.value} | <strong>Course:</strong> ${courseSelect.value}</p>
                        </div>
                    `;
                }
                successModal.classList.add('active');
            } else {
                alert(`Registration Successful for ${fullNameInput.value}!`);
            }
            registerForm.reset();
            if (strengthBar) strengthBar.className = 'strength-bar';
            if (strengthText) {
                strengthText.textContent = 'Strength';
                strengthText.style.color = 'var(--text-muted)';
            }
            document.querySelectorAll('.form-group').forEach(fg => {
                fg.classList.remove('has-success', 'has-error');
            });
        } else {
            // Scroll to the first error
            const firstError = registerForm.querySelector('.has-error');
            if (firstError) {
                firstError.scrollIntoView({ behavior: 'smooth', block: 'center' });
            }
        }
    });
});
