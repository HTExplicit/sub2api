<template>
  <div v-if="!showTable" class="space-y-3">
    <template v-if="loading">
      <div v-for="i in 5" :key="i" class="rounded-lg border border-gray-200 bg-white p-4 dark:border-dark-700 dark:bg-dark-900">
        <div class="space-y-3">
          <div v-for="column in dataColumns" :key="column.key" class="flex justify-between">
            <div class="h-4 w-20 animate-pulse rounded bg-gray-200 dark:bg-dark-700"></div>
            <div class="h-4 w-32 animate-pulse rounded bg-gray-200 dark:bg-dark-700"></div>
          </div>
          <div v-if="hasActionsColumn" class="border-t border-gray-200 pt-3 dark:border-dark-700">
            <div class="h-8 w-full animate-pulse rounded bg-gray-200 dark:bg-dark-700"></div>
          </div>
        </div>
      </div>
    </template>

    <template v-else-if="!data || data.length === 0">
      <div class="rounded-lg border border-gray-200 bg-white p-12 text-center dark:border-dark-700 dark:bg-dark-900">
        <slot name="empty">
          <div class="flex flex-col items-center">
            <Icon
              name="inbox"
              size="xl"
              class="mb-4 h-12 w-12 text-gray-400 dark:text-dark-500"
            />
            <p class="text-lg font-medium text-gray-900 dark:text-gray-100">
              {{ t('empty.noData') }}
            </p>
          </div>
        </slot>
      </div>
    </template>

    <template v-else>
      <div v-if="selectable" class="flex items-center justify-end gap-2 px-1">
        <label class="flex items-center gap-2 text-sm font-medium text-gray-600 dark:text-gray-300">
          <input
            type="checkbox"
            class="h-4 w-4 rounded border-gray-300 text-primary-600 focus:ring-primary-500 dark:border-dark-600 dark:bg-dark-800"
            :checked="allVisibleSelected"
            :indeterminate="someVisibleSelected"
            data-test="select-all-mobile"
            @change="toggleAllVisible(($event.target as HTMLInputElement).checked)"
          />
          <span>{{ t('common.selectAll') }}</span>
        </label>
      </div>
      <div
        v-for="(row, index) in sortedData"
        :key="resolveRowKey(row, index)"
        class="rounded-lg border border-gray-200 bg-white p-4 dark:border-dark-700 dark:bg-dark-900"
        :class="{
          'cursor-pointer': clickableRows,
          'border-primary-300 bg-primary-50/40 dark:border-primary-700 dark:bg-primary-900/10': selectable && isRowSelected(row, index)
        }"
        @click="clickableRows && emit('rowClick', row)"
      >
        <div class="space-y-3">
          <div v-if="selectable" class="flex justify-end">
            <input
              type="checkbox"
              class="h-4 w-4 rounded border-gray-300 text-primary-600 focus:ring-primary-500 dark:border-dark-600 dark:bg-dark-800"
              :checked="isRowSelected(row, index)"
              :aria-label="getRowSelectionLabel(row, index)"
              data-test="select-row"
              @click.stop
              @change="toggleRowSelection(row, index, ($event.target as HTMLInputElement).checked)"
            />
          </div>
          <div
            v-for="column in dataColumns"
            :key="column.key"
            :data-field="column.key"
            class="flex min-w-0 items-start justify-between gap-4"
          >
            <span class="text-xs font-medium uppercase tracking-wider text-gray-500 dark:text-dark-400">
              {{ column.label }}
            </span>
            <div class="min-w-0 max-w-full [overflow-wrap:anywhere] text-right text-sm text-gray-900 dark:text-gray-100">
              <slot :name="`cell-${column.key}`" :row="row" :value="row[column.key]">
                {{ column.formatter ? column.formatter(row[column.key], row) : row[column.key] }}
              </slot>
            </div>
          </div>
          <div v-if="hasActionsColumn" class="border-t border-gray-200 pt-3 dark:border-dark-700">
            <slot name="cell-actions" :row="row" :value="row['actions']"></slot>
          </div>
        </div>
      </div>
    </template>
  </div>

  <div
    v-else
    ref="tableWrapperRef"
    class="table-wrapper"
    :data-virtual-row-shells="preservingVirtualRowShells ? '' : undefined"
    :class="{
      'is-scrollable': isScrollable
    }"
  >
    <table data-ui="data-table" class="w-full min-w-max">
      <thead class="table-header bg-gray-50 dark:bg-dark-800">
        <tr>
          <th
            v-if="selectable"
            scope="col"
            class="sticky-header-cell w-11 min-w-11 px-3 py-3 text-center"
          >
            <input
              type="checkbox"
              class="h-4 w-4 rounded border-gray-300 text-primary-600 focus:ring-primary-500 dark:border-dark-600 dark:bg-dark-800"
              :checked="allVisibleSelected"
              :indeterminate="someVisibleSelected"
              :aria-label="t('common.selectAll')"
              data-test="select-all"
              @change="toggleAllVisible(($event.target as HTMLInputElement).checked)"
            />
          </th>
          <th
            v-for="(column, index) in displayColumns"
            :key="column.key"
            :data-column="column.key"
            :data-stack="column.stack?.length ? '' : undefined"
            scope="col"
            :aria-sort="isHostSortable(column) ? getColumnAriaSort(column.key) : undefined"
            :class="[
              'sticky-header-cell py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500 dark:text-dark-400',
              getAdaptivePaddingClass(),
              { 'cursor-pointer hover:bg-gray-100 dark:hover:bg-dark-700': isHostSortable(column) },
              getStickyColumnClass(column, index),
              column.class
            ]"
            @click="isHostSortable(column) && handleSort(column.key)"
          >
            <div :class="['flex items-center space-x-1', getHeaderContentAlignmentClass(column)]">
              <template v-if="!column.hostHidden">
                <slot
                  :name="`header-${column.key}`"
                  :column="column"
                  :sort-key="sortKey"
                  :sort-order="sortOrder"
                >
                  <span>{{ column.label }}</span>
                </slot>
                <span
                  v-if="column.sortable"
                  class="inline-flex h-5 w-4 flex-col items-center justify-center"
                  aria-hidden="true"
                >
                  <svg
                    class="h-2.5 w-2.5"
                    :class="getSortIndicatorClass(column.key, 'asc')"
                    fill="currentColor"
                    viewBox="0 0 10 10"
                  >
                    <path d="M5 2L1.5 6.5h7L5 2z" />
                  </svg>
                  <svg
                    class="-mt-0.5 h-2.5 w-2.5"
                    :class="getSortIndicatorClass(column.key, 'desc')"
                    fill="currentColor"
                    viewBox="0 0 10 10"
                  >
                    <path d="M5 8L1.5 3.5h7L5 8z" />
                  </svg>
                </span>
              </template>
              <!-- Stacked parts: one label each under the host's, in cell order. A sortable part sorts by its own key on a
                   click anywhere on its label, or with its sort button (keyboard: the button names the part and the
                   current order; data-sort draws the arrow). -->
              <div
                v-if="column.stack?.length"
                data-ui="th-subs"
                :data-inline="column.stackLayout === 'inline' ? '' : undefined"
                @click.stop
              >
                <div
                  v-for="(part, partIndex) in column.stack"
                  :key="part.key"
                  data-ui="th-sub"
                  :data-line="part.key"
                  :data-sep="partIndex > 0 ? '' : undefined"
                  :data-sort="part.sortable ? getColumnAriaSort(part.key) : undefined"
                  @click="part.sortable && handleSort(part.key)"
                >
                  <slot
                    :name="`header-${part.key}`"
                    :column="part"
                    :sort-key="sortKey"
                    :sort-order="sortOrder"
                  >
                    <span>{{ part.label }}</span>
                  </slot>
                  <button
                    v-if="part.sortable"
                    type="button"
                    data-ui="th-sub-sort"
                    class="inline-flex h-5 w-4 flex-col items-center justify-center"
                    :aria-label="getStackPartSortLabel(part)"
                  >
                    <svg
                      class="h-2.5 w-2.5"
                      :class="getSortIndicatorClass(part.key, 'asc')"
                      fill="currentColor"
                      viewBox="0 0 10 10"
                      aria-hidden="true"
                    >
                      <path d="M5 2L1.5 6.5h7L5 2z" />
                    </svg>
                    <svg
                      class="-mt-0.5 h-2.5 w-2.5"
                      :class="getSortIndicatorClass(part.key, 'desc')"
                      fill="currentColor"
                      viewBox="0 0 10 10"
                      aria-hidden="true"
                    >
                      <path d="M5 8L1.5 3.5h7L5 8z" />
                    </svg>
                  </button>
                </div>
              </div>
            </div>
          </th>
        </tr>
      </thead>
      <tbody class="table-body bg-white dark:bg-dark-900">
        <!-- Loading skeleton -->
        <tr v-if="loading" v-for="i in 5" :key="i" :data-table-divider="i > 1 ? '' : undefined">
          <td v-if="selectable" class="w-11 min-w-11 px-3 py-4">
            <div class="mx-auto h-4 w-4 animate-pulse rounded bg-gray-200 dark:bg-dark-700"></div>
          </td>
          <td v-for="column in displayColumns" :key="column.key" :class="['whitespace-nowrap py-4', getAdaptivePaddingClass()]">
            <div class="animate-pulse">
              <div class="h-4 w-3/4 rounded bg-gray-200 dark:bg-dark-700"></div>
            </div>
          </td>
        </tr>

        <!-- Empty state -->
        <tr v-else-if="!data || data.length === 0">
          <td
            :colspan="tableColumnCount"
            :class="['py-12 text-center text-gray-500 dark:text-dark-400', getAdaptivePaddingClass()]"
          >
            <slot name="empty">
              <div class="flex flex-col items-center">
                <Icon
                  name="inbox"
                  size="xl"
                  class="mb-4 h-12 w-12 text-gray-400 dark:text-dark-500"
                />
                <p class="text-lg font-medium text-gray-900 dark:text-gray-100">
                  {{ t('empty.noData') }}
                </p>
              </div>
            </slot>
          </td>
        </tr>

        <!-- Account-keyed shells keep the tbody stable; only active rows mount cell content. -->
        <template v-else>
          <tr
            v-if="preservingVirtualRowShells || virtualPaddingTop > 0"
            aria-hidden="true"
            :style="virtualPaddingTop > 0 ? undefined : { display: 'none' }"
          >
            <td :colspan="tableColumnCount"
                :style="{ height: virtualPaddingTop + 'px', padding: 0, border: 'none' }">
            </td>
          </tr>
          <tr
            v-for="item in renderRows"
            :key="item.key"
            v-memo="[item.active ? {} : null, item.index]"
            :data-row-id="item.active ? item.key : undefined"
            :data-index="item.index"
            :data-table-divider="item.active && item.index > 0 ? '' : undefined"
            :aria-hidden="item.active ? undefined : 'true'"
            :style="item.active ? undefined : { display: 'none' }"
            :ref="item.measure ? measureElement : undefined"
            class="hover:bg-gray-50 dark:hover:bg-dark-800"
            :class="{
              'cursor-pointer': clickableRows,
              'bg-primary-50/40 dark:bg-primary-900/10': selectable && isRowSelected(item.row, item.index)
            }"
            @click="clickableRows && emit('rowClick', item.row)"
          >
            <DataTableRowContent v-if="item.active" :row="item.row" :index="item.index">
              <template #default="r">
                <td v-if="selectable" class="w-11 min-w-11 px-3 py-4 text-center">
                  <input
                    type="checkbox"
                    class="h-4 w-4 rounded border-gray-300 text-primary-600 focus:ring-primary-500 dark:border-dark-600 dark:bg-dark-800"
                    :checked="isRowSelected(r.row, r.index)"
                    :aria-label="getRowSelectionLabel(r.row, r.index)"
                    data-test="select-row"
                    @click.stop
                    @change="toggleRowSelection(r.row, r.index, ($event.target as HTMLInputElement).checked)"
                  />
                </td>
                <td
                  v-for="(column, colIndex) in displayColumns"
                  :key="column.key"
                  :data-column="column.key"
                  :data-stack="column.stack?.length ? '' : undefined"
                  :class="[
                    'whitespace-nowrap py-4 text-sm text-gray-900 dark:text-gray-100',
                    getAdaptivePaddingClass(),
                    getStickyColumnClass(column, colIndex),
                    column.class
                  ]"
                >
                  <slot v-if="!column.stack?.length || (!column.hostHidden && !column.cellLabel)"
                        :name="`cell-${column.key}`"
                        :row="r.row"
                        :value="r.row[column.key]">
                    {{ column.formatter
                       ? column.formatter(r.row[column.key], r.row)
                       : r.row[column.key] }}
                  </slot>
                  <!-- Stacked parts keep their original column slots and order. -->
                  <div
                    v-if="column.stack?.length"
                    data-ui="cell-lines"
                    :data-inline="column.stackLayout === 'inline' ? '' : undefined"
                    :data-host-line="column.cellLabel || column.hostHidden ? '' : undefined"
                  >
                    <div v-if="column.cellLabel && !column.hostHidden" data-ui="cell-line" :data-line="column.key">
                      <span data-ui="cell-line-label">{{ column.cellLabel }}</span>
                      <div data-ui="cell-line-value">
                        <slot :name="`cell-${column.key}`"
                              :row="r.row"
                              :value="r.row[column.key]">
                          {{ column.formatter
                             ? column.formatter(r.row[column.key], r.row)
                             : r.row[column.key] }}
                        </slot>
                      </div>
                    </div>
                    <div v-for="part in column.stack" :key="part.key" data-ui="cell-line" :data-line="part.key">
                      <span v-if="part.cellLabel" data-ui="cell-line-label">{{ part.cellLabel === true ? part.label : part.cellLabel }}</span>
                      <div data-ui="cell-line-value">
                        <slot :name="`cell-${part.key}`"
                              :row="r.row"
                              :value="r.row[part.key]">
                          {{ part.formatter
                             ? part.formatter(r.row[part.key], r.row)
                             : r.row[part.key] }}
                        </slot>
                      </div>
                    </div>
                  </div>
                </td>
              </template>
            </DataTableRowContent>
          </tr>
          <tr
            v-if="preservingVirtualRowShells || virtualPaddingBottom > 0"
            aria-hidden="true"
            data-table-divider
            :style="virtualPaddingBottom > 0 ? undefined : { display: 'none' }"
          >
            <td :colspan="tableColumnCount"
                :style="{ height: virtualPaddingBottom + 'px', padding: 0, border: 'none' }">
            </td>
          </tr>
        </template>
      </tbody>
    </table>
  </div>
</template>

<script setup lang="ts">
import { computed, ref, shallowRef, onMounted, onUnmounted, watch, nextTick } from 'vue'
import { useVirtualizer, observeElementRect as observeElementRectDefault } from '@tanstack/vue-virtual'
import { useI18n } from 'vue-i18n'
import type { Column, StackPart } from './types'
import { flattenStackedColumns, inColumnOrder } from './columnStack'
import DataTableRowContent from './DataTableRowContent.vue'
import Icon from '@/components/icons/Icon.vue'
import { flatThemeActive } from '@/utils/flatTheme'

const { t } = useI18n()

const desktopViewportQuery = '(min-width: 768px)'
const isDesktopViewport = ref(
  typeof window === 'undefined' ? true : window.matchMedia(desktopViewportQuery).matches
)
// Console theme: phones keep the table (it scrolls sideways) instead of the stacked cards.
const showTable = computed(() => isDesktopViewport.value || flatThemeActive.value)

const emit = defineEmits<{
  sort: [key: string, order: 'asc' | 'desc']
  rowClick: [row: any]
  'update:selectedKeys': [keys: Array<string | number>]
  selectionChange: [keys: Array<string | number>]
}>()

// 表格容器引用
const tableWrapperRef = ref<HTMLElement | null>(null)
const isScrollable = ref(false)

// --- 虚拟滚动「整表空白」根治 ---
// 根因:本组件根 .table-wrapper 为 flex:1 / min-h-0,高度由父级 flex 链决定。@tanstack 虚拟化器
// 仅在 observeElementRect 回调里写 scrollRect;一旦该回调读到 0 高度(加载瞬间 flex 未结算,或
// 滚动中动态行高校正触发的 reflow),scrollRect 被钉死为 0 → calculateRange 返回 null → 整表空白。
// 对策(见下方 virtualizer 选项):
//   1) 覆写 observeElementRect,直接丢弃 height<=0 的读数,scrollRect 永不被钉成 0;
//   2) initialRect 给一屏兜底高度,首个有效读数到来前也有行可渲染,绝不空白。
// 兜底高度:表格区域大致 = 视口高度 - 顶栏/外边距/筛选/分页 ≈ 320px
const estimatedViewportHeight = () => {
  if (typeof window === 'undefined') return 600
  return Math.max(window.innerHeight - 320, 400)
}

// 覆写默认 observeElementRect:过滤掉 0 高度读数(根治整表空白的关键)
const observeElementRectNonZero = (
  instance: any,
  cb: (rect: { width: number; height: number }) => void
) => observeElementRectDefault(instance, (rect) => {
  if (rect.height > 0) cb(rect)
})

// 检查是否可滚动
const checkScrollable = () => {
  if (tableWrapperRef.value) {
    isScrollable.value = tableWrapperRef.value.scrollWidth > tableWrapperRef.value.clientWidth
  }
}

// 监听尺寸变化
let resizeObserver: ResizeObserver | null = null
let resizeHandler: (() => void) | null = null
let desktopViewportMediaQuery: MediaQueryList | null = null
let desktopViewportListener: ((event: MediaQueryListEvent) => void) | null = null

const detachDesktopTableTracking = () => {
  resizeObserver?.disconnect()
  resizeObserver = null
  if (resizeHandler) {
    window.removeEventListener('resize', resizeHandler)
    resizeHandler = null
  }
}

const attachDesktopTableTracking = () => {
  checkScrollable()
  if (tableWrapperRef.value && typeof ResizeObserver !== 'undefined') {
    resizeObserver = new ResizeObserver(checkScrollable)
    resizeObserver.observe(tableWrapperRef.value)
  } else {
    // 降级方案：不支持 ResizeObserver 时使用 window resize
    resizeHandler = checkScrollable
    window.addEventListener('resize', resizeHandler)
  }
}

onMounted(() => {
  if (typeof window !== 'undefined') {
    desktopViewportMediaQuery = window.matchMedia(desktopViewportQuery)
    isDesktopViewport.value = desktopViewportMediaQuery.matches
    desktopViewportListener = (event: MediaQueryListEvent) => {
      isDesktopViewport.value = event.matches
    }
    if (typeof desktopViewportMediaQuery.addEventListener === 'function') {
      desktopViewportMediaQuery.addEventListener('change', desktopViewportListener)
    } else {
      desktopViewportMediaQuery.addListener(desktopViewportListener)
    }
  }
})

onUnmounted(() => {
  detachDesktopTableTracking()
  if (desktopViewportMediaQuery && desktopViewportListener) {
    if (typeof desktopViewportMediaQuery.removeEventListener === 'function') {
      desktopViewportMediaQuery.removeEventListener('change', desktopViewportListener)
    } else {
      desktopViewportMediaQuery.removeListener(desktopViewportListener)
    }
    desktopViewportListener = null
  }
  desktopViewportMediaQuery = null
})

interface Props {
  columns: Column[]
  data: any[]
  loading?: boolean
  stickyFirstColumn?: boolean
  stickyActionsColumn?: boolean
  rowKey?: string | ((row: any) => string | number)
  /**
   * Default sort configuration (only applied when there is no persisted sort state)
   */
  defaultSortKey?: string
  defaultSortOrder?: 'asc' | 'desc'
  /**
   * Persist sort state (key + order) to localStorage using this key.
   * If provided, DataTable will load the stored sort state on mount.
   */
  sortStorageKey?: string
  /**
   * Enable server-side sorting mode. When true, clicking sort headers
   * will emit 'sort' events instead of performing client-side sorting.
   */
  serverSideSort?: boolean
  /** Emit 'rowClick' on row/card click and show pointer cursor (interactive cells should @click.stop) */
  clickableRows?: boolean
  /** Estimated row height in px for the virtualizer (default 56) */
  estimateRowHeight?: number
  /** Number of rows to render beyond the visible area (default 5) */
  overscan?: number
  /**
   * Only virtualize when the row count exceeds this threshold (default 100).
   * Smaller lists render in full, avoiding the scroll-compensation jank caused by
   * estimated-vs-actual row heights when rows have variable height.
   */
  virtualizeThreshold?: number
  /** Keep account-keyed empty TR shells outside large virtual windows. */
  preserveVirtualRowShells?: boolean
  /** Enable controlled row selection. Stable row keys are strongly recommended. */
  selectable?: boolean
  /** Selected row keys. Keys outside the current data page are preserved. */
  selectedKeys?: Array<string | number>
  /** Accessible label for a row selection checkbox. */
  selectionLabel?: string | ((row: any) => string)
}

const props = withDefaults(defineProps<Props>(), {
  loading: false,
  stickyFirstColumn: true,
  stickyActionsColumn: true,
  defaultSortOrder: 'asc',
  serverSideSort: false,
  preserveVirtualRowShells: false,
  selectable: false,
  selectedKeys: () => []
})

const sortKey = ref<string>('')
const sortOrder = ref<'asc' | 'desc'>('asc')

type PersistedSortState = {
  key: string
  order: 'asc' | 'desc'
}

const collator = new Intl.Collator(undefined, {
  numeric: true,
  sensitivity: 'base'
})

const getSortableKeys = () => {
  const keys = new Set<string>()
  // stacked parts keep their own sort (and a persisted sort on them stays valid)
  for (const col of allColumnsFlat.value) {
    if (col.sortable) keys.add(col.key)
  }
  return keys
}

const normalizeSortKey = (candidate: string) => {
  if (!candidate) return ''
  const sortableKeys = getSortableKeys()
  return sortableKeys.has(candidate) ? candidate : ''
}

const normalizeSortOrder = (candidate: any): 'asc' | 'desc' => {
  return candidate === 'desc' ? 'desc' : 'asc'
}

const readPersistedSortState = (): PersistedSortState | null => {
  if (!props.sortStorageKey) return null
  try {
    const raw = localStorage.getItem(props.sortStorageKey)
    if (!raw) return null
    const parsed = JSON.parse(raw) as Partial<PersistedSortState>
    const key = normalizeSortKey(typeof parsed.key === 'string' ? parsed.key : '')
    if (!key) return null
    return { key, order: normalizeSortOrder(parsed.order) }
  } catch (e) {
    console.error('[DataTable] Failed to read persisted sort state:', e)
    return null
  }
}

const writePersistedSortState = (state: PersistedSortState) => {
  if (!props.sortStorageKey) return
  try {
    localStorage.setItem(props.sortStorageKey, JSON.stringify(state))
  } catch (e) {
    console.error('[DataTable] Failed to persist sort state:', e)
  }
}

const resolveInitialSortState = (): PersistedSortState | null => {
  const persisted = readPersistedSortState()
  if (persisted) return persisted

  const key = normalizeSortKey(props.defaultSortKey || '')
  if (!key) return null
  return { key, order: normalizeSortOrder(props.defaultSortOrder) }
}

const applySortState = (state: PersistedSortState | null) => {
  if (!state) return
  sortKey.value = state.key
  sortOrder.value = state.order
}

const getSortIndicatorClass = (key: string, order: 'asc' | 'desc') => {
  return sortKey.value === key && sortOrder.value === order
    ? 'text-primary-600 dark:text-primary-400'
    : 'text-gray-300 transition-colors dark:text-dark-500'
}

const getColumnAriaSort = (key: string) => {
  if (sortKey.value !== key) return 'none'
  return sortOrder.value === 'asc' ? 'ascending' : 'descending'
}

// A stacked part's sort button (aria-sort belongs to a column header, so the order is in the button's name)
const getStackPartSortLabel = (part: StackPart) => {
  const order = getColumnAriaSort(part.key)
  if (order === 'ascending') return t('common.sortByColumnAscending', { column: part.label })
  if (order === 'descending') return t('common.sortByColumnDescending', { column: part.label })
  return t('common.sortByColumn', { column: part.label })
}

const getHeaderContentAlignmentClass = (column: Column) => {
  const className = column.class || ''
  if (className.includes('text-center')) return 'justify-center'
  if (className.includes('text-right')) return 'justify-end'
  return 'justify-start'
}

const isNullishOrEmpty = (value: any) => value === null || value === undefined || value === ''

const toFiniteNumberOrNull = (value: any): number | null => {
  if (typeof value === 'number') return Number.isFinite(value) ? value : null
  if (typeof value === 'boolean') return value ? 1 : 0
  if (typeof value === 'string') {
    const trimmed = value.trim()
    if (!trimmed) return null
    const n = Number(trimmed)
    return Number.isFinite(n) ? n : null
  }
  return null
}

const toSortableString = (value: any): string => {
  if (value === null || value === undefined) return ''
  if (typeof value === 'string') return value
  if (typeof value === 'number' || typeof value === 'boolean') return String(value)
  if (value instanceof Date) return value.toISOString()
  try {
    return JSON.stringify(value)
  } catch {
    return String(value)
  }
}

const compareSortValues = (a: any, b: any): number => {
  const aEmpty = isNullishOrEmpty(a)
  const bEmpty = isNullishOrEmpty(b)
  if (aEmpty && bEmpty) return 0
  if (aEmpty) return 1
  if (bEmpty) return -1

  const aNum = toFiniteNumberOrNull(a)
  const bNum = toFiniteNumberOrNull(b)
  if (aNum !== null && bNum !== null) {
    if (aNum === bNum) return 0
    return aNum < bNum ? -1 : 1
  }

  const aStr = toSortableString(a)
  const bStr = toSortableString(b)
  const res = collator.compare(aStr, bStr)
  if (res === 0) return 0
  return res < 0 ? -1 : 1
}
const resolveStableRowKey = (row: any): string | number | undefined => {
  if (typeof props.rowKey === 'function') {
    const key = props.rowKey(row)
    return key ?? undefined
  }
  if (typeof props.rowKey === 'string' && props.rowKey) {
    const key = row?.[props.rowKey]
    return key ?? undefined
  }
  const key = row?.id
  return key ?? undefined
}

const resolveRowKey = (row: any, index: number) => resolveStableRowKey(row) ?? index

// --- Stacked cells (Column.stack) ---
// A column that carries stacked parts draws them as lines of its cell. That layout is the console theme's: without the
// theme, and from a column's stackBelow width up, every part is a column of its own again (upstream's table). One
// media query per stackBelow width; the widths the viewport has reached are kept in a set that changes only when a
// breakpoint is crossed.
const stackWidthsKey = computed(() => {
  const widths = new Set<number>()
  for (const column of props.columns) {
    if (column.stack?.length && column.stackBelow) widths.add(column.stackBelow)
  }
  return [...widths].sort((a, b) => a - b).join(',')
})
const stackWidthsReached = shallowRef<ReadonlySet<number>>(new Set())
let stackWidthQueries: Array<{ width: number; query: MediaQueryList }> = []

const readStackWidths = () => {
  const reached = new Set<number>()
  for (const { width, query } of stackWidthQueries) {
    if (query.matches) reached.add(width)
  }
  stackWidthsReached.value = reached
}

const detachStackWidthQueries = () => {
  for (const { query } of stackWidthQueries) {
    if (typeof query.removeEventListener === 'function') {
      query.removeEventListener('change', readStackWidths)
    } else {
      query.removeListener(readStackWidths)
    }
  }
  stackWidthQueries = []
}

watch(
  stackWidthsKey,
  (key) => {
    detachStackWidthQueries()
    if (key && typeof window !== 'undefined' && typeof window.matchMedia === 'function') {
      stackWidthQueries = key.split(',').map((width) => ({
        width: Number(width),
        query: window.matchMedia(`(min-width: ${width}px)`)
      }))
      for (const { query } of stackWidthQueries) {
        if (typeof query.addEventListener === 'function') {
          query.addEventListener('change', readStackWidths)
        } else {
          query.addListener(readStackWidths)
        }
      }
    }
    readStackWidths()
  },
  { immediate: true }
)

onUnmounted(detachStackWidthQueries)

const isStackedNow = (column: Column) =>
  flatThemeActive.value &&
  !!column.stack?.length &&
  (!column.stackBelow || !stackWidthsReached.value.has(column.stackBelow))

// The columns drawn: stacked hosts carry their parts; everything else is one column per key, in upstream's order.
const displayColumns = computed<Column[]>(() => {
  const result: Column[] = []
  for (const column of props.columns) {
    if (isStackedNow(column)) {
      result.push(column)
    } else {
      result.push(...flattenStackedColumns([column]))
    }
  }
  return inColumnOrder(result)
})
// Every column, parts in place (the cards on phones, the sortable keys).
const allColumnsFlat = computed(() => flattenStackedColumns(props.columns))

// A hidden host keeps only its parts' lines: no label, no sort of its own.
const isHostSortable = (column: Column) => !!column.sortable && !column.hostHidden

const dataColumns = computed(() => allColumnsFlat.value.filter((column) => column.key !== 'actions'))
const columnsSignature = computed(() =>
  displayColumns.value
    .map((column) => {
      const own = `${column.key}:${isHostSortable(column) ? '1' : '0'}`
      if (!column.stack?.length) return own
      return `${own}[${column.stack.map((part) => `${part.key}:${part.sortable ? '1' : '0'}`).join(',')}]`
    })
    .join('|')
)

watch(
  showTable,
  async (isDesktop) => {
    detachDesktopTableTracking()
    if (!isDesktop) return
    await nextTick()
    attachDesktopTableTracking()
  },
  { immediate: true, flush: 'post' }
)

// 数据/列变化时重新检查滚动状态
watch(
  [() => props.data.length, columnsSignature],
  async () => {
    await nextTick()
    checkScrollable()
  },
  { flush: 'post' }
)

const handleSort = (key: string) => {
  let newOrder: 'asc' | 'desc' = 'asc'
  if (sortKey.value === key) {
    newOrder = sortOrder.value === 'asc' ? 'desc' : 'asc'
  }

  if (props.serverSideSort) {
    // Server-side sort mode: emit event and update internal state for UI feedback
    sortKey.value = key
    sortOrder.value = newOrder
    emit('sort', key, newOrder)
  } else {
    // Client-side sort mode: just update internal state
    sortKey.value = key
    sortOrder.value = newOrder
  }
}

const sortedData = computed(() => {
  // Server-side sort mode: return data as-is (server handles sorting)
  if (props.serverSideSort || !sortKey.value || !props.data) return props.data

  const key = sortKey.value
  const order = sortOrder.value

  // Stable sort (tie-break with original index) to avoid jitter when values are equal.
  return props.data
    .map((row, index) => ({ row, index }))
    .sort((a, b) => {
      const cmp = compareSortValues(a.row?.[key], b.row?.[key])
      if (cmp !== 0) return order === 'asc' ? cmp : -cmp
      return a.index - b.index
    })
    .map(item => item.row)
})

const tableColumnCount = computed(() => displayColumns.value.length + (props.selectable ? 1 : 0))
const selectedKeySet = computed(() => new Set(props.selectedKeys))
const visibleRowKeys = computed(() =>
  (sortedData.value ?? []).map((row, index) => resolveRowKey(row, index))
)
const allVisibleSelected = computed(() =>
  visibleRowKeys.value.length > 0
  && visibleRowKeys.value.every((key) => selectedKeySet.value.has(key))
)
const someVisibleSelected = computed(() => {
  if (allVisibleSelected.value) return false
  return visibleRowKeys.value.some((key) => selectedKeySet.value.has(key))
})

const emitSelection = (next: Set<string | number>) => {
  const keys = Array.from(next)
  emit('update:selectedKeys', keys)
  emit('selectionChange', keys)
}

const isRowSelected = (row: any, index: number) =>
  selectedKeySet.value.has(resolveRowKey(row, index))

const getRowSelectionLabel = (row: any, index: number) => {
  if (typeof props.selectionLabel === 'function') return props.selectionLabel(row)
  if (props.selectionLabel) return props.selectionLabel
  return `${t('common.selectOption')} ${resolveRowKey(row, index)}`
}

const toggleRowSelection = (row: any, index: number, checked: boolean) => {
  const next = new Set(props.selectedKeys)
  const key = resolveRowKey(row, index)
  if (checked) next.add(key)
  else next.delete(key)
  emitSelection(next)
}

const toggleAllVisible = (checked: boolean) => {
  const next = new Set(props.selectedKeys)
  for (const key of visibleRowKeys.value) {
    if (checked) next.add(key)
    else next.delete(key)
  }
  emitSelection(next)
}

// --- Virtual scrolling ---
// 是否启用虚拟化:仅桌面端且行数超过阈值时开启。小列表全量渲染,彻底绕开虚拟器的
// 估算/测量/滚动补偿链路,消除可变行高导致的滚动抖动。
const shouldVirtualize = computed(() =>
  showTable.value && (sortedData.value?.length ?? 0) > (props.virtualizeThreshold ?? 100)
)
const preservingVirtualRowShells = computed(() =>
  props.preserveVirtualRowShells && shouldVirtualize.value
)

const rowVirtualizer = useVirtualizer<HTMLElement, Element>(computed(() => ({
  count: shouldVirtualize.value ? (sortedData.value?.length ?? 0) : 0,
  getScrollElement: () => tableWrapperRef.value,
  // 用行主键(与模板 :key 一致)而非默认的 index 作为 itemSizeCache 键,
  // 这样排序/筛选/跨阈值来回都能复用正确的已测行高,而不是残留的按 index 缓存 → 消除高度校正抖动。
  // Selection already caches these keys; size updates need only the primitive
  // key, without walking every reactive row again.
  getItemKey: (index: number) => visibleRowKeys.value[index] ?? index,
  estimateSize: () => props.estimateRowHeight ?? 56,
  overscan: props.overscan ?? 5,
  // 兜底高度:首个有效高度读数到来前,先按一屏渲染,避免空白帧
  initialRect: { width: 0, height: estimatedViewportHeight() },
  // 关键:过滤 0 高度读数,杜绝 scrollRect 被钉成 0 → calculateRange 返回 null → 整表空白
  observeElementRect: observeElementRectNonZero,
  // Account windows consume precomputed row sizes in the observer delivery phase.
  useAnimationFrameWithResizeObserver: !preservingVirtualRowShells.value,
})))
const rowVirtualizerInstance = rowVirtualizer.value
// TanStack has no public unobserve method for a row that remains connected.
const rowMeasurementObserver = (rowVirtualizerInstance as unknown as {
  observer: { unobserve: (node: Element) => void }
}).observer

const virtualItems = computed(() => rowVirtualizer.value.getVirtualItems())

const virtualPaddingTop = computed(() => {
  const items = virtualItems.value
  return items.length > 0 ? items[0].start : 0
})

const virtualPaddingBottom = computed(() => {
  const items = virtualItems.value
  if (items.length === 0) return 0
  return rowVirtualizer.value.getTotalSize() - items[items.length - 1].end
})

const pendingMeasurements = new Set<HTMLElement>()
let measurementQueued = false
const scheduleMeasurements = () => {
  if (measurementQueued) return
  measurementQueued = true
  void nextTick(() => {
    measurementQueued = false
    const instance = rowVirtualizer.value
    instance.measureElement(null)
    for (const node of pendingMeasurements) {
      if (node.isConnected) instance.measureElement(node)
    }
    pendingMeasurements.clear()
  })
}
const measureElement = (el: any) => {
  if (!(el instanceof HTMLElement)) return
  const instance = rowVirtualizerInstance
  const key = instance.options.getItemKey(Number(el.dataset.index))
  if (instance.elementsCache.get(key) === el) return
  pendingMeasurements.add(el)
  scheduleMeasurements()
}

type RowIdentityToken = string | number | object | symbol

const rowIdentityKeys = computed<RowIdentityToken[]>(() =>
  (sortedData.value ?? []).map((row) => {
    const stableKey = resolveStableRowKey(row)
    if (stableKey !== undefined) return stableKey

    // Object references survive pure reordering but change across page/filter results.
    // Primitive rows have no stable identity, so force conservative invalidation.
    return row !== null && typeof row === 'object' ? row : Symbol('unstable-row')
  })
)

const hasSameRowIdentitySet = (
  current: RowIdentityToken[],
  previous: RowIdentityToken[]
) => {
  if (current.length !== previous.length) return false
  const currentKeys = new Set(current)
  const previousKeys = new Set(previous)
  // Duplicate keys make row-to-cache ownership ambiguous, even when the unique
  // key set looks unchanged (for example [1, 1, 2] -> [1, 2, 2]).
  if (currentKeys.size !== current.length || previousKeys.size !== previous.length) return false
  return [...currentKeys].every(key => previousKeys.has(key))
}

watch(
  rowIdentityKeys,
  (current, previous) => {
    if (hasSameRowIdentitySet(current, previous)) return

    // The virtualizer owns caches across option updates. A new page/filter result
    // must release detached rows and sizes, while pure reordering keeps them.
    rowVirtualizer.value.measureElement(null)
    rowVirtualizer.value.measure()
    for (const element of rowVirtualizer.value.elementsCache.values()) {
      pendingMeasurements.add(element as HTMLElement)
    }
    if (pendingMeasurements.size) scheduleMeasurements()
  },
  { flush: 'post' }
)

type RenderRow = {
  key: string | number
  index: number
  row: any
  measure: boolean
  active: boolean
}

// Every table mode uses the same keyed TR and row-content boundary. Opted-in
// virtual lists keep only the empty shells outside the active window.
const renderRows = computed<RenderRow[]>(() => {
  const data = sortedData.value ?? []
  const keys = visibleRowKeys.value
  if (!shouldVirtualize.value) {
    return data.map((row, index) => ({ key: keys[index], index, row, measure: false, active: true }))
  }

  const items = virtualItems.value
  if (!preservingVirtualRowShells.value) {
    return items.map(item => ({
      key: keys[item.index], index: item.index, row: data[item.index], measure: true, active: true
    }))
  }

  const activeIndexes = new Set(items.map(item => item.index))
  const activeKeys = new Set(items.map(item => item.key))
  // Hidden shells stay connected. Release only leaving rows before the DOM
  // patch so ResizeObserver cannot replace their real cached height with zero.
  for (const [key, node] of rowVirtualizerInstance.elementsCache) {
    if (!activeKeys.has(key)) {
      rowMeasurementObserver.unobserve(node)
      rowVirtualizerInstance.elementsCache.delete(key)
      pendingMeasurements.delete(node as HTMLElement)
    }
  }
  for (const node of pendingMeasurements) {
    if (!activeIndexes.has(Number(node.dataset.index))) pendingMeasurements.delete(node)
  }
  return data.map((row, index) => {
    const active = activeIndexes.has(index)
    return { key: keys[index], index, row, measure: active, active }
  })
})

const hasActionsColumn = computed(() => {
  return allColumnsFlat.value.some(column => column.key === 'actions')
})

const hasSelectColumn = computed(() => {
  return displayColumns.value.length > 0 && displayColumns.value[0].key === 'select'
})

// 生成固定列的 CSS 类
const getStickyColumnClass = (column: Column, index: number) => {
  const classes: string[] = []

  if (props.stickyFirstColumn) {
    // 如果第一列是勾选列，固定前两列（勾选+名称）
    if (hasSelectColumn.value) {
      if (index === 0) {
        classes.push('sticky-col sticky-col-left-first')
      } else if (index === 1) {
        classes.push('sticky-col sticky-col-left-second')
      }
    } else {
      // 否则只固定第一列
      if (index === 0) {
        classes.push('sticky-col sticky-col-left')
      }
    }
  }

  // 操作列固定（最后一列）
  if (props.stickyActionsColumn && column.key === 'actions') {
    classes.push('sticky-col sticky-col-right')
  }

  return classes.join(' ')
}

// 根据列数自适应调整内边距
const getAdaptivePaddingClass = () => {
  const columnCount = displayColumns.value.length

  // 列数越多，内边距越小
  if (columnCount >= 10) {
    return 'px-2' // 8px
  } else if (columnCount >= 7) {
    return 'px-3' // 12px
  } else if (columnCount >= 5) {
    return 'px-4' // 16px
  } else {
    return 'px-6' // 24px (原始值)
  }
}

// Init + keep persisted sort state consistent with current columns
const didInitSort = ref(false)

onMounted(() => {
  const initial = resolveInitialSortState()
  applySortState(initial)
  didInitSort.value = true
})

watch(
  columnsSignature,
  () => {
    // If current sort key is no longer sortable/visible, fall back to default/persisted.
    const normalized = normalizeSortKey(sortKey.value)
    if (!sortKey.value) {
      const initial = resolveInitialSortState()
      applySortState(initial)
      return
    }

    if (!normalized) {
      const fallback = resolveInitialSortState()
      if (fallback) {
        applySortState(fallback)
      } else {
        sortKey.value = ''
        sortOrder.value = 'asc'
      }
    }
  },
  { flush: 'post' }
)

watch(
  [sortKey, sortOrder],
  ([nextKey, nextOrder]) => {
    if (!didInitSort.value) return
    if (!props.sortStorageKey) return
    const key = normalizeSortKey(nextKey)
    if (!key) return
    writePersistedSortState({ key, order: normalizeSortOrder(nextOrder) })
  },
  { flush: 'post' }
)

defineExpose({
  virtualizer: rowVirtualizer,
  shouldVirtualize,
  sortedData,
  resolveRowKey,
  tableWrapperEl: tableWrapperRef,
})
</script>

<style scoped>
/* 表格横向滚动 */
.table-wrapper {
  --select-col-width: 52px; /* 勾选列宽度：px-6 (24px*2) + checkbox (16px) */
  position: relative;
  overflow-x: auto;
  overflow-y: auto;
  flex: 1;
  min-height: 0;
  isolation: isolate;
}

/* 表头容器，确保在滚动时覆盖表体内容 */
.table-wrapper .table-header {
  position: sticky;
  top: 0;
  z-index: 200;
  background-color: rgb(249 250 251);
}

.dark .table-wrapper .table-header {
  background-color: rgb(31 41 55);
}

/* 表体保持在表头下方 */
.table-body {
  position: relative;
  z-index: 0;
  border-top-width: 1px;
}

.table-body,
.table-body > tr[data-table-divider] {
  border-color: rgb(var(--theme-line-gray-200, var(--theme-color-gray-200, 229 231 235)));
}

.dark .table-body,
.dark .table-body > tr[data-table-divider] {
  border-color: rgb(var(--theme-line-dark-700, var(--theme-color-dark-700, 51 65 85)));
}

/* Logical rows own their divider without a sibling selector as the virtual window changes. */
.table-body > tr[data-table-divider] {
  border-top-width: 1px;
}

/* 所有表头单元格固定在顶部 */
.sticky-header-cell {
  position: sticky;
  top: 0;
  z-index: 210; /* 必须高于所有表体内容 */
  background-color: rgb(249 250 251);
}

.dark .sticky-header-cell {
  background-color: rgb(31 41 55);
}

/* Sticky 列基础样式 */
.sticky-col {
  position: sticky;
  z-index: 20; /* 表体固定列 */
}

/* 单列固定（无勾选列时） */
.sticky-col-left {
  left: 0;
}

/* 双列固定（有勾选列时）：第一列（勾选） */
.sticky-col-left-first {
  left: 0;
}

/* 双列固定（有勾选列时）：第二列（名称） */
.sticky-col-left-second {
  left: var(--select-col-width);
}

/* 操作列固定 */
.sticky-col-right {
  right: 0;
}

/* 表头 sticky 列 - 需要比普通表头单元格更高的 z-index */
.sticky-header-cell.sticky-col {
  z-index: 220; /* 高于普通表头单元格和表体固定列 */
}

/* 表体 sticky 列背景 */
tbody .sticky-col {
  background-color: white;
}

.dark tbody .sticky-col {
  background-color: rgb(17 24 39);
}

/* hover 状态保持 */
tbody tr:hover .sticky-col {
  background-color: rgb(249 250 251);
}

.dark tbody tr:hover .sticky-col {
  background-color: rgb(31 41 55);
}

/* 阴影只在可滚动时显示 */
/* 单列固定右侧阴影 */
.is-scrollable .sticky-col-left::after {
  content: '';
  position: absolute;
  top: 0;
  right: 0;
  bottom: 0;
  width: 10px;
  transform: translateX(100%);
  background: linear-gradient(to right, rgba(0, 0, 0, 0.08), transparent);
  pointer-events: none;
}

/* 双列固定：只在第二列显示阴影 */
.is-scrollable .sticky-col-left-second::after {
  content: '';
  position: absolute;
  top: 0;
  right: 0;
  bottom: 0;
  width: 10px;
  transform: translateX(100%);
  background: linear-gradient(to right, rgba(0, 0, 0, 0.08), transparent);
  pointer-events: none;
}

/* 操作列左侧阴影 */
.is-scrollable .sticky-col-right::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  bottom: 0;
  width: 10px;
  transform: translateX(-100%);
  background: linear-gradient(to left, rgba(0, 0, 0, 0.08), transparent);
  pointer-events: none;
}

/* 暗色模式阴影 */
.dark .is-scrollable .sticky-col-left::after,
.dark .is-scrollable .sticky-col-left-second::after {
  background: linear-gradient(to right, rgba(0, 0, 0, 0.2), transparent);
}

.dark .is-scrollable .sticky-col-right::before {
  background: linear-gradient(to left, rgba(0, 0, 0, 0.2), transparent);
}
</style>

<style>
/* ==========================================================================
   终极悬浮滚动条防丢器 (Sledgehammer Override)
   绕过 style.css 中 `* { scrollbar-color: transparent }` 的全局悬停隐身诅咒！
   ========================================================================== */

/* 1. 废除全局针对所有元素的 scrollbar-width 设定，拿回 Chrome/Safari 下 Webkit 滚动条规则的控制权！ */
.table-wrapper {
  scrollbar-width: auto !important; /* 阻止 Chrome 121 退化到原生 Mac 闪隐滚动条 */
}

/* 2. 重写 Webkit 滚动层，全部加上 !important 强制覆盖透明悬停陷阱 */
.table-wrapper::-webkit-scrollbar {
  height: 12px !important;
  width: 12px !important;
  display: block !important;
  background-color: transparent !important;
}

.table-wrapper::-webkit-scrollbar-track {
  background-color: rgba(0, 0, 0, 0.03) !important;
  border-radius: 6px !important;
  margin: 0 4px !important;
}
.dark .table-wrapper::-webkit-scrollbar-track {
  background-color: rgba(255, 255, 255, 0.05) !important;
}

/* 常驻、不透明的滑块，无视鼠标是否 hover 都在那！ */
.table-wrapper::-webkit-scrollbar-thumb {
  background-color: rgba(107, 114, 128, 0.75) !important; 
  border-radius: 6px !important;
  border: 2px solid transparent !important;
  background-clip: padding-box !important;
  -webkit-appearance: none !important;
}
.table-wrapper::-webkit-scrollbar-thumb:hover {
  background-color: rgba(75, 85, 99, 0.9) !important;
}

.dark .table-wrapper::-webkit-scrollbar-thumb {
  background-color: rgba(156, 163, 175, 0.75) !important;
}
.dark .table-wrapper::-webkit-scrollbar-thumb:hover {
  background-color: rgba(209, 213, 219, 0.9) !important;
}

/* 3. 仅给真正的 Firefox 留的后路 */
@supports (-moz-appearance:none) {
  .table-wrapper {
    scrollbar-width: thin !important;
    scrollbar-color: rgba(156, 163, 175, 0.5) rgba(0, 0, 0, 0.03) !important;
  }
  .dark .table-wrapper {
    scrollbar-color: rgba(75, 85, 99, 0.5) rgba(255, 255, 255, 0.05) !important;
  }
}
</style>
