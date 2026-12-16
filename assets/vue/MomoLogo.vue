<script setup lang="ts">
withDefaults(defineProps<{ size?: number | string }>(), { size: 48 })
const gid = `momo-g-${Math.random().toString(36).slice(2, 8)}`
</script>

<template>
  <svg :width="size" :height="size" viewBox="0 0 512 512" role="img" aria-label="Momo">
    <defs><linearGradient :id="gid" x1="80" y1="90" x2="420" y2="460" gradientUnits="userSpaceOnUse"><stop stop-color="#FFB36B"/><stop offset="1" stop-color="#FF6F6B"/></linearGradient></defs>
    <path d="M256 134C296 92 452 98 452 266C452 376 364 450 256 450C222 450 192 443 166 431L76 466C94 438 101 413 100 391C75 357 60 315 60 266C60 98 216 92 256 134Z" :fill="`url(#${gid})`"/><path d="M262 117C260 64 308 32 380 40C374 98 328 128 262 117Z" fill="#45B787"/><circle cx="152" cy="282" r="31" fill="#FFF6EF"/><circle cx="244" cy="282" r="31" fill="#FFF6EF"/><path d="M354 218C359.456 258.176 375.824 274.544 416 280C375.824 285.456 359.456 301.824 354 342C348.544 301.824 332.176 285.456 292 280C332.176 274.544 348.544 258.176 354 218Z" fill="#FFF6EF"/>
  </svg>
</template>
