<template>
  <div class="navbar">
    <hamburger id="hamburger-container" :is-active="sidebar.opened" class="hamburger-container" @toggleClick="toggleSideBar" />

    <breadcrumb id="breadcrumb-container" class="breadcrumb-container" />

    <div class="right-menu">
      <template v-if="device!=='mobile'">
        <search id="header-search" class="right-menu-item" />

        <error-log class="errLog-container right-menu-item hover-effect" />

        <screenfull id="screenfull" class="right-menu-item hover-effect" />

        <el-tooltip content="全局大小" effect="dark" placement="bottom">
          <size-select id="size-select" class="right-menu-item hover-effect" />
        </el-tooltip>

      </template>

      <el-dropdown class="avatar-container right-menu-item hover-effect" trigger="click">
        <div class="avatar-wrapper">
          <!-- <img :src="avatar+'?imageView2/1/w/80/h/80'" class="user-avatar"> -->
		  <!-- <i class="el-icon-user-solid" size="80px"></i> -->
		  <svg t="1663314042775" class="icon" viewBox="0 0 1024 1024" version="1.1" xmlns="http://www.w3.org/2000/svg" p-id="2541" width="32" height="32"><path d="M512 72.239859c59.417284 0 117.028571 11.558377 171.208466 34.494533 52.373898 22.213757 99.329806 53.818695 139.784127 94.273015 40.454321 40.454321 72.059259 87.410229 94.273015 139.784127 22.936155 54.179894 34.494533 111.791182 34.494533 171.208466s-11.558377 117.028571-34.494533 171.208466c-22.213757 52.373898-53.818695 99.329806-94.273015 139.784127-40.454321 40.454321-87.410229 72.059259-139.784127 94.273015-54.179894 22.936155-111.791182 34.494533-171.208466 34.494533s-117.028571-11.558377-171.208466-34.494533c-52.373898-22.213757-99.329806-53.818695-139.784127-94.273015-40.454321-40.454321-72.059259-87.410229-94.273015-139.784127-22.936155-54.179894-34.494533-111.791182-34.494533-171.208466s11.558377-117.028571 34.494533-171.208466c22.213757-52.373898 53.818695-99.329806 94.273015-139.784127 40.454321-40.454321 87.410229-72.059259 139.784127-94.273015 54.179894-22.936155 111.791182-34.494533 171.208466-34.494533m0-72.239859C229.180952 0 0 229.180952 0 512S229.180952 1024 512 1024s511.8194-229.361552 511.8194-512S794.638448 0 512 0z" fill="#2c2c2c" p-id="2542"></path><path d="M723.662787 712.646208c-7.765785 0-15.35097 2.708995-21.491358 7.585185-53.999295 42.621517-120.279365 65.738272-190.171429 65.738272s-136.172134-23.116755-190.171429-65.738272c-6.140388-4.87619-13.725573-7.585185-21.491358-7.585185-32.507937 0-46.955908 41.17672-21.310758 61.223281 64.112875 50.567901 145.021517 80.728042 232.973545 80.728042s168.86067-30.160141 232.973545-80.728042c25.46455-20.046561 11.197178-61.22328-21.310758-61.223281z" fill="#2c2c2c" p-id="2543"></path></svg>
          <i class="el-icon-caret-bottom" />
		  
        </div>
        <el-dropdown-menu slot="dropdown">
          <router-link to="/">
            <el-dropdown-item>仪表板</el-dropdown-item>
          </router-link>
          <el-dropdown-item divided @click.native="logout">
            <span style="display:block;">注销</span>
          </el-dropdown-item>
        </el-dropdown-menu>
      </el-dropdown>
    </div>
  </div>
</template>

<script>
import { mapGetters } from 'vuex'
import Breadcrumb from '@/components/Breadcrumb'
import Hamburger from '@/components/Hamburger'
import ErrorLog from '@/components/ErrorLog'
import Screenfull from '@/components/Screenfull'
import SizeSelect from '@/components/SizeSelect'
import Search from '@/components/HeaderSearch'

export default {
  components: {
    Breadcrumb,
    Hamburger,
    ErrorLog,
    Screenfull,
    SizeSelect,
    Search
  },
  computed: {
    ...mapGetters([
      'sidebar',
      'avatar',
      'device'
    ])
  },
  methods: {
    toggleSideBar() {
      this.$store.dispatch('app/toggleSideBar')
    },
    async logout() {
      await this.$store.dispatch('user/logout')
      this.$router.push(`/login?redirect=${this.$route.fullPath}`)
    }
  }
}
</script>

<style lang="scss" scoped>
.navbar {
  height: 50px;
  overflow: hidden;
  position: relative;
  background: #fff;
  box-shadow: 0 1px 4px rgba(0,21,41,.08);

  .hamburger-container {
    line-height: 46px;
    height: 100%;
    float: left;
    cursor: pointer;
    transition: background .3s;
    -webkit-tap-highlight-color:transparent;

    &:hover {
      background: rgba(0, 0, 0, .025)
    }
  }

  .breadcrumb-container {
    float: left;
  }

  .errLog-container {
    display: inline-block;
    vertical-align: top;
  }

  .right-menu {
    float: right;
    height: 100%;
    line-height: 50px;

    &:focus {
      outline: none;
    }

    .right-menu-item {
      display: inline-block;
      padding: 0 8px;
      height: 100%;
      font-size: 18px;
      color: #5a5e66;
      vertical-align: text-bottom;

      &.hover-effect {
        cursor: pointer;
        transition: background .3s;

        &:hover {
          background: rgba(0, 0, 0, .025)
        }
      }
    }

    .avatar-container {
      margin-right: 30px;

      .avatar-wrapper {
        margin-top: 5px;
        position: relative;

        .user-avatar {
          cursor: pointer;
          width: 40px;
          height: 40px;
          border-radius: 10px;
        }

        .el-icon-caret-bottom {
          cursor: pointer;
          position: absolute;
          right: -20px;
          top: 25px;
          font-size: 12px;
        }
      }
    }
  }
}
</style>
