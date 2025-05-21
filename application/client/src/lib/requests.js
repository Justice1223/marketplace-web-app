import {local} from "$lib/origin.js"
import {redirect} from "@sveltejs/kit"

import setCookieParser from "set-cookie-parser"

export async function fetchOrDefault(route, def, error = false) {

    try {
        const result = await fetch(`${local}${route}`, {
            method: "GET",
            credentials: "include",
        });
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

export async function whoami(csrfToken) {
    const response = await fetch(`${local}/api/auth/whoami`, {
        method: "GET",
        credentials: "include",
        headers: {
            'X-CSRF-TOKEN': csrfToken
        }
    });

    if (!response.ok) {
        console.log("Bad stuff");
        return {
            "user_details": null
        }
    } 

    return await response.json();
}

export async function logout(csrfToken) {
    const response = await fetch(`${local}/api/auth/logout`, {
        method: "GET",
        credentials: "include",
        headers: {
            'X-CSRF-TOKEN': csrfToken
        }
    }); 

    return response;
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
    return await fetchOrDefault(`/api/listing/${id}`, "unknown", false);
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

export async function getAllLocations() {
    return await fetchOrDefault("/api/location/all", []);
}

export async function getUserPublic(id) {
    return await fetchOrDefault(`/api/user/${id}`, {});
}

export async function postRequest(route, body, cookies, request) {
    const csrfToken = cookies.get("csrf_access_token");
    console.log("All cookies upon request:");
    console.log(request.headers.get('cookie'))


    const response = await fetch(`${local}${route}`, {
        method: 'POST',
        credentials: 'include',
        headers: {
            'X-CSRF-TOKEN': csrfToken,
            'cookie': request.headers.get('cookie'),
            'eat-shit-and-die': "diedie"
        },
        body: body
    });

    const setCookie = response.headers.get('set-cookie');

    if (setCookie) {

        const newCookies = setCookieParser.parse(setCookie, {
            map: true
        });

        console.log(newCookies);
        for (const name in newCookies) {
            const newCookie = newCookies[name];
            cookies.set(name, newCookie.value, {
                path: newCookie.path || '/',
                httpOnly: newCookie.httpOnly,
                secure: newCookie.secure,
                sameSite: "lax",
                maxAge: newCookie.maxAge
            });
        }

        console.log("Setting response cookie!!!!!!!!!!");
    }

    const json = await response.json();
    if (json.goto) {
        redirect(303, json.goto);
    }

    return json;
}
