import { getUserPublic, getListing } from '$lib/requests.js';


export async function load({params}) {
    const sellerInfo = await getUserPublic(params.seller_id);
    const listingInfo = await getListing(params.listing_id);

    console.log(sellerInfo);
    console.log(listingInfo);

    return {
        seller: sellerInfo,
        listing: listingInfo
    };
}