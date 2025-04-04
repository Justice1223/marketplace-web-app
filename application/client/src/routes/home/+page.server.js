import {local} from "$lib/origin.js"

export const load = async() => {
    const categories = await fetch(`${local}/api/categories`);
    
    if (!categories.ok) {
        return { categories: [] }
    }
    return {
        categories: await categories.json()
    };
};