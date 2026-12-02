import React from 'react'

/** Admin login screen logo. */
export default function UltimaPressLogo() {
  return (
    <div className="up-brand-logo">
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img src="/brand/versed-mark.svg" alt="" width={64} height={64} />
      <span>Versed Sites</span>
    </div>
  )
}

/** The square app icon, used in the admin header and on the dashboard. */
export function UltimaPressMark({ size = 28 }: { size?: number }) {
  return (
    /* eslint-disable-next-line @next/next/no-img-element */
    <img
      src="/brand/versed-mark.svg"
      alt="Versed Sites"
      width={size}
      height={size}
      style={{ display: 'block', borderRadius: Math.round(size * 0.24) }}
    />
  )
}
