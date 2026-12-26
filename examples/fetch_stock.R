# Fetch a Korean stock snapshot from aikstockdata.com public JSON feeds.
# Dependencies: install.packages(c("httr", "jsonlite"))
# Usage: Rscript examples/fetch_stock.R 005930

library(httr)
library(jsonlite)

args <- commandArgs(trailingOnly = TRUE)
ticker <- if (length(args) >= 1) trimws(args[[1]]) else "005930"

# Always validate and preserve 6-digit KRX tickers as character strings.
if (!grepl("^\\d{6}$", ticker)) {
  stop(sprintf("Invalid 6-digit KRX ticker: '%s' (expected e.g. '005930')", ticker))
}

base_url <- "https://aikstockdata.com/data/public"
ua <- user_agent("aikstockdata-r-example/1.0 (+https://github.com/na77tech-creator/aikstockdata)")

# Preserve a real numeric 0; convert only NULL, NA, or empty string to "n/a".
fmt_value <- function(x) {
  if (is.null(x) || length(x) == 0) {
    return("n/a")
  }
  val <- x[[1]]
  if (is.null(val) || length(val) == 0) {
    return("n/a")
  }
  if (length(val) == 1 && is.na(val)) {
    return("n/a")
  }
  if (is.character(val) && !nzchar(val)) {
    return("n/a")
  }
  as.character(val)
}

# Live s/<code>.json exposes name_ko / name_en (there is no top-level "name").
pick_name <- function(stock) {
  for (key in c("name", "name_ko", "name_en")) {
    v <- stock[[key]]
    if (!is.null(v) && length(v) == 1 && !is.na(v) && nzchar(as.character(v))) {
      return(v)
    }
  }
  NULL
}

fetch_json <- function(path) {
  url <- paste0(base_url, "/", sub("^/", "", path))
  resp <- GET(url, ua, add_headers(Accept = "application/json"), timeout(15))
  stop_for_status(resp)
  fromJSON(content(resp, as = "text", encoding = "UTF-8"), simplifyVector = FALSE)
}

index_data <- fetch_json("index.json")
cov <- index_data[["coverage"]]
fresh <- index_data[["freshness"]]

cat(sprintf(
  "coverage (published / universe): %s / %s\n",
  fmt_value(if (is.list(cov)) cov[["published_n"]] else NULL),
  fmt_value(if (is.list(cov)) cov[["universe_n"]] else NULL)
))
cat(sprintf(
  "freshness: %s (quote_as_of %s)\n",
  fmt_value(if (is.list(fresh)) fresh[["status"]] else NULL),
  fmt_value(if (is.list(fresh)) fresh[["quote_as_of"]] else NULL)
))

stock_data <- fetch_json(sprintf("s/%s.json", ticker))
quote_obj <- if (is.list(stock_data[["quote"]])) stock_data[["quote"]] else stock_data

resolved_code <- stock_data[["code"]]
if (is.null(resolved_code) || !nzchar(as.character(resolved_code))) {
  resolved_code <- ticker
}

cat(sprintf("ticker: %s\n", fmt_value(resolved_code)))
cat(sprintf("name:   %s\n", fmt_value(pick_name(stock_data))))
cat(sprintf("close:  %s\n", fmt_value(quote_obj[["close"]])))
cat(sprintf("volume: %s\n", fmt_value(quote_obj[["volume"]])))
cat("source: https://aikstockdata.com/ (non-commercial, attribution)\n")
