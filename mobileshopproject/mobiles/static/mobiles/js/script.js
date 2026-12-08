// Mobile Shop Inventory System - JavaScript
// 1. Form validation: no field can be left empty.
// 2. Asks for confirmation before deleting a mobile.

document.addEventListener('DOMContentLoaded', function () {

    // ---------- Form validation (Add and Edit pages) ----------
    var forms = document.querySelectorAll('.mobile-form');

    forms.forEach(function (form) {
        form.addEventListener('submit', function (event) {
            var isValid = true;
            var inputs = form.querySelectorAll('input[type="text"]');

            inputs.forEach(function (input) {
                var errorSpan = input.parentElement.querySelector('.error-message');
                var label = input.parentElement.querySelector('label').innerText;

                if (input.value.trim() === '') {
                    isValid = false;
                    input.classList.add('input-error');
                    errorSpan.innerText = label + ' cannot be empty.';
                } else {
                    input.classList.remove('input-error');
                    errorSpan.innerText = '';
                }
            });

            if (!isValid) {
                event.preventDefault();   // stop the form from being submitted
                alert('Please fill in all the fields.');
            }
        });

        // Remove the red error as soon as the user starts typing
        form.querySelectorAll('input[type="text"]').forEach(function (input) {
            input.addEventListener('input', function () {
                if (input.value.trim() !== '') {
                    input.classList.remove('input-error');
                    input.parentElement.querySelector('.error-message').innerText = '';
                }
            });
        });
    });

    // ---------- Delete confirmation (View Mobiles page) ----------
    var deleteForms = document.querySelectorAll('.delete-form');

    deleteForms.forEach(function (form) {
        form.addEventListener('submit', function (event) {
            if (!confirm('Are you sure you want to delete this mobile?')) {
                event.preventDefault();
            }
        });
    });
});
