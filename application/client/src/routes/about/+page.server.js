// File Name: +page.server.js
// Creator: 
// Description: Prepares a list of team members to be passed to the page component

// Import base path
import { base } from "$app/paths";
// Import team member data
import { memberDetails } from "$lib/members";

// Server side load function that runs before the page is rendered
export const load = async () => {
    const pageData = memberDetails.entries();

    const teamMembers = [];
    // Iterate through each entry and format properly
    for (const entry of pageData) {
        teamMembers.push({
            name: entry[0],
            ...entry[1]
        });
    }

    // Return the data to the Svelte page
    return {
        team: teamMembers,
    }

}
