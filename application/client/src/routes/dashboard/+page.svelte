# Dashboard Page
<script>
    import { onMount } from 'svelte';
    
    let userProfile = {
        name: 'Samanta Doe',
        joinedDate: 'February 06, 2017',
        avatar: '/image/placeholder.jpg'
    };

    let listings = [
        {
            id: 'ng3D5hAMHPqjQrM',
            title: 'Macbook Pro 15inch',
            image: '/image/placeholder.jpg',
            postedOn: 'Jun 27, 2017',
            status: 'Active',
            location: 'Dhaka,Bangladesh',
            category: 'Laptops'
        },
        {
            id: 'ng3D5hAMHPqjQrM2',
            title: 'Study Table Combo',
            image: '/image/placeholder.jpg',
            postedOn: 'Feb 12, 2017',
            status: 'Active',
            location: 'USA',
            category: 'Laptops'
        }
    ];

    let stats = {
        favoriteAds: 5,
        archivedAds: 12,
        pendingApproval: 23
    };
</script>

<div class="dashboard-container">
    <!-- User Profile Section -->
    <div class="profile-section">
        <div class="profile-card">
            <img src={userProfile.avatar} alt={userProfile.name} class="profile-avatar"/>
            <h2>{userProfile.name}</h2>
            <p>Joined {userProfile.joinedDate}</p>
            <button class="edit-profile-btn">Edit Profile</button>
        </div>

        <!-- Sidebar Navigation -->
        <nav class="dashboard-nav">
            <button class="nav-item active">
                <span class="icon">📋</span>
                My Ads
            </button>
            <button class="nav-item">
                <span class="icon">⭐</span>
                Favourite Ads
                <span class="count">{stats.favoriteAds}</span>
            </button>
            <button class="nav-item">
                <span class="icon">📦</span>
                Archived Ads
                <span class="count">{stats.archivedAds}</span>
            </button>
            <button class="nav-item">
                <span class="icon">⏳</span>
                Pending Approval
                <span class="count">{stats.pendingApproval}</span>
            </button>
            <button class="nav-item">
                <span class="icon">🚪</span>
                Logout
            </button>
            <button class="nav-item delete-account">
                <span class="icon">🗑️</span>
                Delete Account
            </button>
        </nav>
    </div>

    <!-- Listings Section -->
    <div class="listings-section">
        <h1>My Ads</h1>
        <div class="listings-table">
            <div class="table-header">
                <div class="col">IMAGE</div>
                <div class="col">PRODUCT TITLE</div>
                <div class="col">CATEGORY</div>
                <div class="col">ACTION</div>
            </div>
            {#each listings as listing}
                <div class="table-row">
                    <div class="col">
                        <img src={listing.image} alt={listing.title} class="product-thumbnail"/>
                    </div>
                    <div class="col product-info">
                        <h3>{listing.title}</h3>
                        <div class="details">
                            <p>Ad ID: {listing.id}</p>
                            <p>Posted on: {listing.postedOn}</p>
                            <p class="status">Status: <span class="active">{listing.status}</span></p>
                            <p>Location: {listing.location}</p>
                        </div>
                    </div>
                    <div class="col">{listing.category}</div>
                    <div class="col actions">
                        <button class="action-btn view" title="View">👁️</button>
                        <button class="action-btn edit" title="Edit">✏️</button>
                        <button class="action-btn delete" title="Delete">🗑️</button>
                    </div>
                </div>
            {/each}
        </div>
    </div>
</div>

<style>
    .dashboard-container {
        display: flex;
        gap: 2rem;
        padding: 2rem;
        max-width: 1400px;
        margin: 0 auto;
    }

    .profile-section {
        flex: 0 0 300px;
    }

    .profile-card {
        background: white;
        border-radius: 8px;
        padding: 2rem;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 2rem;
    }

    .profile-avatar {
        width: 120px;
        height: 120px;
        border-radius: 50%;
        margin-bottom: 1rem;
    }

    .edit-profile-btn {
        background: #4C6EF5;
        color: white;
        border: none;
        padding: 0.5rem 1.5rem;
        border-radius: 4px;
        cursor: pointer;
        margin-top: 1rem;
    }

    .dashboard-nav {
        background: white;
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }

    .nav-item {
        display: flex;
        align-items: center;
        width: 100%;
        padding: 1rem;
        border: none;
        background: none;
        text-align: left;
        cursor: pointer;
        border-bottom: 1px solid #eee;
    }

    .nav-item.active {
        background: #4C6EF5;
        color: white;
    }

    .nav-item .icon {
        margin-right: 0.5rem;
    }

    .nav-item .count {
        margin-left: auto;
        background: #e9ecef;
        padding: 0.2rem 0.5rem;
        border-radius: 12px;
        font-size: 0.8rem;
    }

    .delete-account {
        color: #dc3545;
    }

    .listings-section {
        flex: 1;
        background: white;
        border-radius: 8px;
        padding: 2rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }

    .listings-table {
        width: 100%;
        margin-top: 2rem;
    }

    .table-header {
        display: grid;
        grid-template-columns: 100px 1fr 150px 120px;
        padding: 1rem;
        background: #f8f9fa;
        border-radius: 8px 8px 0 0;
        font-weight: bold;
    }

    .table-row {
        display: grid;
        grid-template-columns: 100px 1fr 150px 120px;
        padding: 1rem;
        border-bottom: 1px solid #eee;
        align-items: center;
    }

    .product-thumbnail {
        width: 80px;
        height: 80px;
        object-fit: cover;
        border-radius: 4px;
    }

    .product-info h3 {
        margin: 0 0 0.5rem 0;
    }

    .details {
        font-size: 0.9rem;
        color: #6c757d;
    }

    .status .active {
        color: #28a745;
    }

    .actions {
        display: flex;
        gap: 0.5rem;
    }

    .action-btn {
        background: none;
        border: none;
        cursor: pointer;
        font-size: 1.2rem;
        padding: 0.3rem;
        border-radius: 4px;
    }

    .action-btn:hover {
        background: #f8f9fa;
    }
</style> 