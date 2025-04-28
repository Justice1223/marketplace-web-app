// File Name: +page.server.js
// Creator: 
// Description: Get and display details of a specific team member from the URL, and throw an error if the data is invalid

// Import SvelteKit's error utility
import {error} from "@sveltejs/kit"
// Import team member data
import { memberDetails } from '$lib/members'

// Server side load function that runs before the page is rendered
export const load = ({params}) => {
    // Check if the member exists
    if (!memberDetails.has(params.name_id)) {
    // If the member doesn't exist, throw a 404 error 
        error(404, `Member ${params.name_id} does not exist`);
    }

    const memberInfo = memberDetails.get(params.name_id);

    // Return the data to the Svelte page
    return {
        name: params.name_id,
        ...memberInfo,
    };
}
