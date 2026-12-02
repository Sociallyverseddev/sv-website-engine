import React from 'react'

import { LoginCode } from '@/components/admin/TwoFactor/LoginCode.client'

const BeforeLogin: React.FC = () => {
  return (
    <div>
      <p>
        <b>Welcome to Versed Sites.</b> Log in to manage your website.
      </p>
      <LoginCode />
      <p>Based on <a href="https://github.com/mrwebtv/ultimapress" target="_blank" rel="noreferrer">UltimaPress by Mr Web</a>.</p>
    </div>
  )
}

export default BeforeLogin
