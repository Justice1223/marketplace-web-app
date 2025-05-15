import {local} from "$lib/origin.js"

async function fetchOrDefault(route, def, error = false) {

    try {
        const result = await fetch(`${local}${route}`);
        if (!result.ok) {
            if (error) {
                console.error("Fetch Failed: " + result.status);
            }

            return def;
        } else {
            return await result.json();
        }
    } catch (e) {
        console.error(`Fetch Failed: ${e}`);
        return def;
    }

}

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

export async function getCategory(id) {
    const category = await fetchOrDefault(`/api/categories/${id}`, {
        category_id: 0,
        category_name: "No Category",
        category_symbol: "help"
    }, false);

    return category;
}

export async function getListing(id) {
    return await fetchOrDefault(`/api/listing/${id}`, {}, false);
}

export function buildQueryParams(paramNames) {
    let outputString = "";

    let queryPart = "";

    let v = 0;
    for (let i = 0; i < paramNames.length; i++) {
        if (paramNames[i].v === null) {
            continue;
        }
        v++;

        queryPart += `${paramNames[i].n}=${paramNames[i].v}`;

        if (i < paramNames.length - 1) {
            queryPart += "&";
        }
    }

    if (v != 0) {
        outputString += "?" + queryPart;
    }

    console.log(outputString);
    return outputString;
}

export async function getLocation(id) {
    return await fetchOrDefault(`/api/location/${id}`, {});
}

export async function getUserPublic(id) {
    return await fetchOrDefault(`/api/user/${id}`, {});
}
