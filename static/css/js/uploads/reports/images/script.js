// ===========================================
// MediVision AI - script.js
// ===========================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("MediVision AI Loaded Successfully!");

    // ==========================
    // Smooth Scroll
    // ==========================

    const links = document.querySelectorAll('a[href^="#"]');

    links.forEach(link => {

        link.addEventListener("click", function (e) {

            e.preventDefault();

            const target = document.querySelector(this.getAttribute("href"));

            if (target) {

                target.scrollIntoView({

                    behavior: "smooth"

                });

            }

        });

    });

    // ==========================
    // Navbar Shadow
    // ==========================

    const header = document.querySelector("header");

    window.addEventListener("scroll", function () {

        if (window.scrollY > 50) {

            header.style.boxShadow = "0 5px 20px rgba(0,0,0,0.2)";

        }

        else {

            header.style.boxShadow = "none";

        }

    });

    // ==========================
    // Active Navigation Link
    // ==========================

    const sections = document.querySelectorAll("section");

    const navLinks = document.querySelectorAll(".nav-links a");

    window.addEventListener("scroll", () => {

        let current = "";

        sections.forEach(section => {

            const sectionTop = section.offsetTop - 120;

            const sectionHeight = section.clientHeight;

            if (pageYOffset >= sectionTop) {

                current = section.getAttribute("id");

            }

        });

        navLinks.forEach(link => {

            link.classList.remove("active");

            if (link.getAttribute("href") === "#" + current) {

                link.classList.add("active");

            }

        });

    });

    // ==========================
    // Hero Button Animation
    // ==========================

    const button = document.querySelector(".btn");

    if (button) {

        button.addEventListener("mouseenter", function () {

            button.style.transform = "scale(1.05)";

        });

        button.addEventListener("mouseleave", function () {

            button.style.transform = "scale(1)";

        });

    }

    // ==========================
    // Contact Form Validation
    // ==========================

    const form = document.querySelector("form");

    if (form) {

        form.addEventListener("submit", function (e) {

            e.preventDefault();

            const name = form.querySelector('input[type="text"]').value.trim();

            const email = form.querySelector('input[type="email"]').value.trim();

            const message = form.querySelector("textarea").value.trim();

            if (name === "") {

                alert("Please enter your name.");

                return;

            }

            if (email === "") {

                alert("Please enter your email.");

                return;

            }

            if (!email.includes("@")) {

                alert("Please enter a valid email.");

                return;

            }

            if (message === "") {

                alert("Please enter your message.");

                return;

            }

            alert("Message Sent Successfully!");

            form.reset();

        });

    }

    // ==========================
    // Scroll To Top Button
    // ==========================

    const topBtn = document.createElement("button");

    topBtn.innerHTML = "↑";

    topBtn.id = "topBtn";

    document.body.appendChild(topBtn);

    topBtn.style.position = "fixed";
    topBtn.style.right = "20px";
    topBtn.style.bottom = "20px";
    topBtn.style.width = "50px";
    topBtn.style.height = "50px";
    topBtn.style.border = "none";
    topBtn.style.borderRadius = "50%";
    topBtn.style.background = "#0099cc";
    topBtn.style.color = "#fff";
    topBtn.style.fontSize = "22px";
    topBtn.style.cursor = "pointer";
    topBtn.style.display = "none";
    topBtn.style.zIndex = "999";

    window.addEventListener("scroll", function () {

        if (window.scrollY > 300) {

            topBtn.style.display = "block";

        }

        else {

            topBtn.style.display = "none";

        }

    });

    topBtn.addEventListener("click", function () {

        window.scrollTo({

            top: 0,

            behavior: "smooth"

        });

    });

    // ==========================
    // Card Hover Effect
    // ==========================

    const cards = document.querySelectorAll(".card");

    cards.forEach(card => {

        card.addEventListener("mouseenter", function () {

            card.style.transition = "0.3s";

            card.style.transform = "translateY(-10px)";

        });

        card.addEventListener("mouseleave", function () {

            card.style.transform = "translateY(0px)";

        });

    });

    // ==========================
    // Welcome Message
    // ==========================

    setTimeout(function () {

        console.log("Welcome to MediVision AI");

    }, 1000);

});