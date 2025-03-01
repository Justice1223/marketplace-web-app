<script>
    import ProfileImage from "$lib/ProfileImage.svelte"
    let { data } = $props();
</script>

<h1>{data.name}</h1>
<hr>
<ProfileImage imageSrc={data.img} altText="{data.name}'s Profile" />