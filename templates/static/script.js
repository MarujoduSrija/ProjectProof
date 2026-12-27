
document.addEventListener("DOMContentLoaded", function () {

    // Smooth scrolling for links within the page
    document.querySelectorAll('a[href^="#"]').forEach(function (link) {
        link.addEventListener("click", function (event) {
            const target = document.querySelector(
                link.getAttribute("href")
            );

            if (target) {
                event.preventDefault();
                target.scrollIntoView({
                    behavior: "smooth",
                    block: "start"
                });
            }
        });
    });

    // Prevent accidental double-clicks on form submit buttons
    document.querySelectorAll("form").forEach(function (form) {
        form.addEventListener("submit", function () {
            if (form.checkValidity()) {
                const button = form.querySelector(
                    'button[type="submit"]'
                );

                if (button) {
                    button.disabled = true;
                    button.textContent = "Submitting...";
                }
            }
        });
    });

    // Display a small confirmation before leaving a feedback page
    const feedbackForm = document.querySelector(
        'form[action*="/feedback/"]'
    );

    if (feedbackForm) {
        feedbackForm.addEventListener("submit", function (event) {
            const selected = feedbackForm.querySelector(
                'input[name="interest"]:checked'
            );

            if (!selected) {
                event.preventDefault();
                alert("Please select your interest level.");
            }
        });
    }

});
