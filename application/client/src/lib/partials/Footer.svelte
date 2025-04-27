<script>
    import logo from "$lib/images/logo.png";
</script>

<footer>
    <div class="footer-content">
        <div class="footer-logo-section">
            <img src={logo} alt="Gator Exchange Logo" />
            <p>A dedicated group of students from San Francisco State University, working together to create a better buy and sell experience for the community.</p>
        </div>
        
        <div class="footer-links">
            <div class="link-section">
                <h3>Site Pages</h3>
                <ul>
                    <li><a href="/">Home</a></li>
                    <li><a href="/about">About Us</a></li>
                    <li><a href="/faq">FAQ</a></li>
                    <li><a href="/contact">Contact</a></li>
                </ul>
            </div>

            <div class="link-section">
                <h3>Policies</h3>
                <ul>
                    <li><a href="/terms">Terms & Conditions</a></li>
                    <li><a href="/privacy">Privacy Policy</a></li>
                    <li><a href="/guidelines">Community Guidelines</a></li>
                    <li><a href="/safety">Safety Tips</a></li>
                </ul>
            </div>

            <div class="link-section">
                <h3>Help & Support</h3>
                <ul>
                    <li><a href="/help">Help Center</a></li>
                    <li><a href="/report">Report an Issue</a></li>
                    <li><a href="/feedback">Feedback</a></li>
                    <li><a href="/support">Support</a></li>
                </ul>
            </div>
        </div>
    </div>
    <div class="footer-bottom">
        <p>© 2024 Gator Exchange - SFSU Software Engineering Project CSC 648-848, Spring 2024. For Demonstration Only</p>
    </div>
</footer>

<style>
    footer {
        width: 100%;
        background-color: #2e2a6e;
        color: #ffffff;
        padding: 4em 0 0 0;
    }

    .footer-content {
        max-width: 1200px;
        margin: 0 auto;
        display: flex;
        justify-content: space-between;
        padding: 0 2em;
        gap: 4em;
    }

    .footer-logo-section {
        flex: 1;
        max-width: 300px;
    }

    .footer-logo-section img {
        height: 5em;
        margin-bottom: 1em;
    }

    .footer-logo-section p {
        color: #b8b8b8;
        line-height: 1.6;
        font-size: 0.9em;
    }

    .footer-links {
        flex: 2;
        display: flex;
        justify-content: space-between;
        gap: 2em;
    }

    .link-section h3 {
        color: #ffffff;
        margin-bottom: 1.5em;
        font-size: 1.2em;
        font-weight: 500;
    }

    .link-section ul {
        list-style: none;
        padding: 0;
        margin: 0;
    }

    .link-section ul li {
        margin-bottom: 0.8em;
    }

    .link-section ul li a {
        color: #b8b8b8;
        text-decoration: none;
        font-size: 0.9em;
        transition: color 0.2s ease;
    }

    .link-section ul li a:hover {
        color: #ffffff;
    }

    .footer-bottom {
        margin-top: 4em;
        padding: 1.5em 0;
        text-align: center;
        border-top: 1px solid rgba(255, 255, 255, 0.1);
    }

    .footer-bottom p {
        color: #b8b8b8;
        font-size: 0.8em;
        margin: 0;
    }

    @media screen and (max-width: 768px) {
        .footer-content {
            flex-direction: column;
            gap: 2em;
            padding: 0 1.5em;
        }

        .footer-logo-section {
            max-width: 100%;
            text-align: center;
        }

        .footer-logo-section img {
            height: 4em;
        }

        .footer-links {
            flex-direction: column;
            gap: 2em;
        }

        .link-section {
            text-align: center;
        }

        .link-section h3 {
            margin-bottom: 1em;
        }

        .footer-bottom {
            margin-top: 2em;
            padding: 1.5em 1em;
        }

        .footer-bottom p {
            font-size: 0.75em;
        }
    }

    @media screen and (max-width: 480px) {
        footer {
            padding: 2em 0 0 0;
        }

        .footer-logo-section img {
            height: 3em;
        }

        .footer-logo-section p {
            font-size: 0.8em;
        }

        .link-section h3 {
            font-size: 1.1em;
        }

        .link-section ul li a {
            font-size: 0.85em;
        }
    }
</style>