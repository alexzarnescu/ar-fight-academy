// AR FIGHT ACADEMY - Main Client JS

document.addEventListener("DOMContentLoaded", () => {
  // 1. Mobile Menu Toggle
  const toggleBtn = document.querySelector(".btn-mobile-toggle");
  const navLinks = document.querySelector(".nav-links");
  if (toggleBtn && navLinks) {
    toggleBtn.addEventListener("click", () => {
      navLinks.classList.toggle("active");
    });
  }

  // 2. Lightbox Gallery
  const galleryItems = document.querySelectorAll(".gallery-item");
  const lightbox = document.getElementById("lightbox-modal");
  const lightboxImg = document.getElementById("lightbox-img");
  const lightboxCaption = document.getElementById("lightbox-caption");
  const closeBtn = document.querySelector(".lightbox-close");
  const prevBtn = document.querySelector(".lightbox-prev");
  const nextBtn = document.querySelector(".lightbox-next");

  let currentIndex = 0;
  const itemsList = Array.from(galleryItems);

  function openLightbox(index) {
    if (!lightbox || index < 0 || index >= itemsList.length) return;
    currentIndex = index;
    const item = itemsList[currentIndex];
    const imgSrc = item.getAttribute("data-full-src") || item.querySelector("img").src;
    const caption = item.getAttribute("data-caption") || "";

    lightboxImg.src = imgSrc;
    if (lightboxCaption) lightboxCaption.textContent = caption;
    lightbox.classList.add("active");
    document.body.style.overflow = "hidden";
  }

  function closeLightbox() {
    if (!lightbox) return;
    lightbox.classList.remove("active");
    document.body.style.overflow = "";
  }

  function showNext() {
    if (itemsList.length === 0) return;
    let nextIndex = (currentIndex + 1) % itemsList.length;
    openLightbox(nextIndex);
  }

  function showPrev() {
    if (itemsList.length === 0) return;
    let prevIndex = (currentIndex - 1 + itemsList.length) % itemsList.length;
    openLightbox(prevIndex);
  }

  if (galleryItems.length > 0 && lightbox) {
    itemsList.forEach((item, idx) => {
      item.addEventListener("click", () => openLightbox(idx));
    });

    if (closeBtn) closeBtn.addEventListener("click", closeLightbox);
    if (nextBtn) nextBtn.addEventListener("click", showNext);
    if (prevBtn) prevBtn.addEventListener("click", showPrev);

    lightbox.addEventListener("click", (e) => {
      if (e.target === lightbox) closeLightbox();
    });

    document.addEventListener("keydown", (e) => {
      if (!lightbox.classList.contains("active")) return;
      if (e.key === "Escape") closeLightbox();
      if (e.key === "ArrowRight") showNext();
      if (e.key === "ArrowLeft") showPrev();
    });
  }

  // 3. Album Filter Tabs
  const filterTabs = document.querySelectorAll(".filter-tab");
  if (filterTabs.length > 0) {
    filterTabs.forEach((tab) => {
      tab.addEventListener("click", () => {
        filterTabs.forEach((t) => t.classList.remove("active"));
        tab.classList.add("active");

        const targetAlbum = tab.getAttribute("data-album");
        const items = document.querySelectorAll(".gallery-item");

        items.forEach((item) => {
          if (targetAlbum === "all" || item.getAttribute("data-album") === targetAlbum) {
            item.style.display = "block";
          } else {
            item.style.display = "none";
          }
        });
      });
    });
  }

  // 4. File input preview (for admin forms)
  const fileInputs = document.querySelectorAll('input[type="file"]');
  fileInputs.forEach((input) => {
    input.addEventListener("change", function () {
      if (this.files && this.files[0]) {
        const previewTargetId = this.getAttribute("data-preview");
        if (previewTargetId) {
          const previewEl = document.getElementById(previewTargetId);
          if (previewEl) {
            const reader = new FileReader();
            reader.onload = function (e) {
              previewEl.src = e.target.result;
              previewEl.style.display = "block";
            };
            reader.readAsDataURL(this.files[0]);
          }
        }
      }
    });
  });
});
