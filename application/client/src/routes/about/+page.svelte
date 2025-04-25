# About Us Page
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
    </div>

    <!-- Introduction Section -->
    <div class="intro-section">
        <div class="intro-content">
            <div class="intro-text">
                <h2>Introduction</h2>
                <p>Welcome to our team's project for CSC648/848 at San Francisco State University. We are a dedicated group of students working together to create innovative software solutions. Our diverse team brings together different skills and perspectives to deliver high-quality results.</p>
                
                <h2>How we can help</h2>
                <p>Our team is committed to developing a user-friendly and efficient marketplace platform that serves the SFSU community. We focus on creating intuitive interfaces, implementing robust security measures, and ensuring reliable performance. Our goal is to provide a seamless experience for users to buy, sell, and exchange items within the university community.</p>
            </div>
            <div class="intro-image">
                <img src="/image/profile_Ryan.jpg" alt="Our Team" />
            </div>
        </div>
    </div>

    <!-- Team Section -->
    <div class="team-section">
        <h2>Our Team</h2>
        <div class="team-grid">
            {#each teamMembers as member}
                <div class="team-member">
                    <div class="member-image">
                        <img src={member.image} alt={member.name} />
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
    }

    .header {
        background: #4C6EF5;
        color: white;
        padding: 2rem;
        text-align: center;
        margin: -2rem -2rem 2rem -2rem;
    }

    .header h1 {
        margin: 0;
        font-size: 2.5rem;
    }

    .intro-section {
        margin-bottom: 4rem;
    }

    .intro-content {
        display: flex;
        gap: 4rem;
        align-items: flex-start;
    }

    .intro-text {
        flex: 1;
    }

    .intro-text h2 {
        color: #333;
        margin-bottom: 1rem;
    }

    .intro-text p {
        color: #666;
        line-height: 1.6;
        margin-bottom: 2rem;
    }

    .intro-image {
        flex: 1;
    }

    .intro-image img {
        width: 100%;
        border-radius: 8px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }

    .team-section {
        margin-top: 4rem;
    }

    .team-section h2 {
        text-align: center;
        margin-bottom: 3rem;
        color: #333;
    }

    .team-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 2rem;
    }

    .team-member {
        text-align: center;
    }

    .member-image {
        margin-bottom: 1rem;
    }

    .member-image img {
        width: 100%;
        aspect-ratio: 1;
        object-fit: cover;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }

    .member-info h3 {
        margin: 0;
        color: #333;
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
    }

    @media (max-width: 480px) {
        .team-grid {
            grid-template-columns: 1fr;
        }
    }
</style>
  