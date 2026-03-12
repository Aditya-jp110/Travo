document.getElementById('registerForm').addEventListener('submit', function(e) {

    const emailInput = document.getElementById('email');
    const passwordInput = document.getElementById('password');
    const emailError = document.getElementById('emailError');
    const passwordError = document.getElementById('passwordError');

    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    const passwordRegex = /^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{8,}$/;

    let isValid = true;

    if (!emailRegex.test(emailInput.value)) {
        emailInput.classList.add('invalid');
        emailError.style.display = 'block';
        isValid = false;
    } else {
        emailInput.classList.remove('invalid');
        emailError.style.display = 'none';
    }

    if (!passwordRegex.test(passwordInput.value)) {
        passwordInput.classList.add('invalid');
        passwordError.style.display = 'block';
        isValid = false;
    } else {
        passwordInput.classList.remove('invalid');
        passwordError.style.display = 'none';
    }

    if (!isValid) {
        e.preventDefault(); // stop only if invalid
    }
});