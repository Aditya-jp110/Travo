// if (isFormValid) block ke andar ye code dalo
const fullname = document.getElementById('fullname').value;
const email = document.getElementById('email').value;
const mobile = document.getElementById('mobile').value;
const password = document.getElementById('password').value;


// GET me data URL ke peeche attach hota hai (Query Parameters)
// Check that the part before the '=' is exactly 'fullname'
// Check that the part before the '=' is exactly 'fullname'
const url = `/register/?fullname=${encodeURIComponent(fullname)}&email=${encodeURIComponent(email)}`;

fetch(url, { 
    method: 'GET',
    headers: {
        'Content-Type': 'application/json'
    }
})
.then(response => response.json())
.then(data => {
    if (data.status === 'success') {
        alert('Welcome to Travo! Entry added to MySQL.');
        window.location.href = '/chatbot/';
    } else {
        alert('Error: ' + data.message);
    }
})
.catch(error => console.error('Error:', error));