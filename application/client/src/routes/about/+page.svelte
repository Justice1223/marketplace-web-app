<script>
    const teamMembers = [
        {
            name: 'Team Member 1',
            role: 'Team Lead / Full Stack Developer',
            image: '/image/profile_Ryan.jpg'
        },
        {
            name: 'Team Member 2',
            role: 'Backend Developer',
            image: '/image/profile_Default.jpg'
        },
        {
            name: 'Team Member 3',
            role: 'Frontend Developer',
            image: '/image/profile_Carter.jpg'
        },
        {
            name: 'Team Member 4',
            role: 'Database Specialist',
            image: '/image/placeholder.jpg'
        }
    ];
</script>

<div class="about-container">
    <!-- Header -->
    <div class="header">
        <h1>About Us</h1>
        <div class="header-underline"></div>
    </div>

    <!-- Introduction Section -->
    <div class="intro-section">
        <div class="intro-content">
            <div class="intro-text">
                <div class="section-header">
                    <h2>Introduction</h2>
                    <div class="section-underline"></div>
                </div>
                <p>Welcome to our team's project for CSC648/848 at San Francisco State University. We are a dedicated group of students working together to create innovative software solutions. Our diverse team brings together different skills and perspectives to deliver high-quality results.</p>
                
                <div class="section-header">
                    <h2>How we can help</h2>
                    <div class="section-underline"></div>
                </div>
                <p>Our team is committed to developing a user-friendly and efficient marketplace platform that serves the SFSU community. We focus on creating intuitive interfaces, implementing robust security measures, and ensuring reliable performance. Our goal is to provide a seamless experience for users to buy, sell, and exchange items within the university community.</p>
            </div>
            <div class="intro-image">
                <img src="/image/profile_Ryan.jpg" alt="Our Team" />
            </div>
        </div>
    </div>

    <!-- Team Section -->
    <div class="team-section">
        <div class="section-header">
            <h2>Our Team</h2>
            <div class="section-underline"></div>
        </div>
        <div class="team-grid">
            {#each teamMembers as member}
                <div class="team-member">
                    <div class="member-image">
                        <img src={member.image} alt={member.name} />
                        <div class="member-overlay"></div>
                    </div>
                    <div class="member-info">
                        <h3>{member.name}</h3>
                        <p>{member.role}</p>
                    </div>
                </div>
            {/each}
        </div>
    </div>
</div>

<style>
    .about-container {
        max-width: 1200px;
        margin: 0 auto;
        padding: 2rem;
        color: #333;
    }

    .header {
        text-align: center;
        margin-bottom: 4rem;
        position: relative;
    }

    .header h1 {
        color: var(--primary-color);
        font-size: 2.5rem;
        margin: 0;
        padding-bottom: 0.5rem;
    }

    .header-underline {
        width: 100px;
        height: 4px;
        background: var(--primary-color);
        margin: 1rem auto;
        border-radius: 2px;
    }

    .section-header {
        margin-bottom: 2rem;
        position: relative;
    }

    .section-header h2 {
        color: var(--primary-color);
        margin: 0;
        padding-bottom: 0.5rem;
    }

    .section-underline {
        width: 60px;
        height: 3px;
        background: var(--primary-color);
        margin-top: 0.5rem;
        border-radius: 2px;
    }

    .intro-section {
        margin-bottom: 4rem;
        background: white;
        border-radius: 12px;
        padding: 2rem;
        box-shadow: 0 2px 4px rgba(76, 110, 245, 0.1);
    }

    .intro-content {
        display: flex;
        gap: 4rem;
        align-items: flex-start;
    }

    .intro-text {
        flex: 1;
    }

    .intro-text p {
        color: #555;
        line-height: 1.8;
        margin-bottom: 2rem;
    }

    .intro-image {
        flex: 1;
    }

    .intro-image img {
        width: 100%;
        border-radius: 8px;
        box-shadow: 0 4px 6px rgba(76, 110, 245, 0.1);
        transition: transform 0.3s ease;
    }

    .intro-image img:hover {
        transform: scale(1.02);
    }

    .team-section {
        padding: 3rem 2rem;
        background: white;
        border-radius: 12px;
        box-shadow: 0 2px 4px rgba(76, 110, 245, 0.1);
        text-align: center;
    }

    .team-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 2rem;
        margin-top: 3rem;
    }

    .team-member {
        text-align: center;
        transition: transform 0.3s ease;
    }

    .team-member:hover {
        transform: translateY(-5px);
    }

    .member-image {
        position: relative;
        margin-bottom: 1rem;
        border-radius: 8px;
        overflow: hidden;
    }

    .member-image img {
        width: 100%;
        aspect-ratio: 1;
        object-fit: cover;
        border-radius: 8px;
        transition: transform 0.3s ease;
    }

    .member-overlay {
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(to top, rgba(76, 110, 245, 0.1), transparent);
        opacity: 0;
        transition: opacity 0.3s ease;
    }

    .team-member:hover .member-overlay {
        opacity: 1;
    }

    .team-member:hover img {
        transform: scale(1.05);
    }

    .member-info h3 {
        color: var(--primary-color);
        margin: 0;
        font-size: 1.2rem;
    }

    .member-info p {
        color: #666;
        margin: 0.5rem 0 0 0;
        font-size: 0.9rem;
    }

    @media (max-width: 1024px) {
        .team-grid {
            grid-template-columns: repeat(2, 1fr);
        }
    }

    @media (max-width: 768px) {
        .intro-content {
            flex-direction: column;
        }

        .intro-image {
            order: -1;
            margin-bottom: 2rem;
        }

        .header h1 {
            font-size: 2rem;
        }
    }

    @media (max-width: 480px) {
        .team-grid {
            grid-template-columns: 1fr;
        }

        .about-container {
            padding: 1rem;
        }

        .intro-section,
        .team-section {
            padding: 1.5rem 1rem;
        }
    }
</style>
  