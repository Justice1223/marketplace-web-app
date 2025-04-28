import { writable } from 'svelte/store';

interface Listing {
    id: string;
    // Add other listing properties as needed
}

// User profile store
export const userProfile = writable({
    name: '',
    joinedDate: '',
    avatar: '/images/profile_Ryan.jpg'
});

// Listings store
export const listings = writable<Listing[]>([]);

// Dashboard stats store
export const dashboardStats = writable({
    favoriteAds: 0,
    archivedAds: 0,
    pendingApproval: 0
});

// Actions
export const fetchUserProfile = async () => {
    try {
        // TODO: Replace with actual API call
        const response = await fetch('/api/user/profile');
        const data = await response.json();
        userProfile.set(data);
    } catch (error) {
        console.error('Error fetching user profile:', error);
    }
};

export const fetchListings = async () => {
    try {
        // TODO: Replace with actual API call
        const response = await fetch('/api/user/listings');
        const data = await response.json();
        listings.set(data);
    } catch (error) {
        console.error('Error fetching listings:', error);
    }
};

export const fetchDashboardStats = async () => {
    try {
        // TODO: Replace with actual API call
        const response = await fetch('/api/user/dashboard-stats');
        const data = await response.json();
        dashboardStats.set(data);
    } catch (error) {
        console.error('Error fetching dashboard stats:', error);
    }
};

export const deleteListing = async (listingId: string) => {
    try {
        // TODO: Replace with actual API call
        await fetch(`/api/listings/${listingId}`, {
            method: 'DELETE'
        });
        
        // Update the listings store
        listings.update(currentListings => 
            currentListings.filter(listing => listing.id !== listingId)
        );
    } catch (error) {
        console.error('Error deleting listing:', error);
    }
}; 