import {local} from "$lib/origin.js"

export async function getCategories() {
    const categories = await fetch(`${local}/api/categories`);

    // Return an empty array of the API request fails 
    if (!categories.ok) {
        console.error("Failed to fetch categories");
        return { categories: [] }
    }
    const categoriesJson = await categories.json();
    console.log(categoriesJson);
    // Return the data as a JSON object if the request succeeds 
    return {
        categories: categoriesJson
    };
}