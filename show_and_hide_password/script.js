const passwordInput = document.getElementById('password');
const togglePassword = document.getElementById('togglePassword');

/*Email validation*/
const  emailInput = document.getElementById('email');
const emailError = document.getElementById('error-message');
const pattern = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
const loginBtn = document.getElementById('login_btn');
loginBtn.addEventListener('click', event => {
    event.preventDefault();
        if(pattern.test(emailInput.value)){
        emailError.style.color = 'green';
        emailError.textContent = 'Successfully submitted!';
    } else {
        emailError.style.color = 'red';
        emailError.textContent = 'Please enter a valid email address.';
    }
});
togglePassword.addEventListener('change', () => {
    if (this.checked) {
        passwordInput.setAttribute('type', 'text');
    } else {
        passwordInput.setAttribute('type', 'password');
    }
});