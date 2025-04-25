<script>
    import Footer from "$lib/partials/Footer.svelte";
    import Header from "$lib/partials/Header.svelte";
    import NavBar from "$lib/partials/NavBar.svelte";

    let {children} = $props();
</script>


<section>
    <Header />
    <NavBar />
    <div>
        {@render children()}
    </div>
    <Footer />
</section>

<style>
    div {
        min-height: 50vh;
    }
</style>