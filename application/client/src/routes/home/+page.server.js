//File Name: page.server.js
//Creator: 
//Description: Gets 'categories' from a remote API and makes data available to the Svelte component

// Import the local origin URL from a shared module
import {local} from "$lib/origin.js"

// Server side function that is called before the page is rendered
export const load = async() => {
    // Get categories data 
    const categories = await fetch(`${local}/api/categories`);
    
    // Return an empty array of the API request fails 
    if (!categories.ok) {
        return { categories: [] }
    }
    
    // Return the data as a JSON object if the request succeeds 
    return {
        categories: await categories.json()
    };
};
