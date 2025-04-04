import {origin} from "$lib/origin.js"

export const load = async({fetch}) => {
    const categories = await fetch(`${origin}/api/categories`);
    
    if (!categories.ok) {
        return { categories: [] }
    }
    return {
        categories: await categories.json()
    };
};