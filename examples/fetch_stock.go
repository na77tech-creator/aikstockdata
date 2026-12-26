// Zero-dependency Go example for fetching a stock snapshot from aikstockdata.com.
// Usage: go run examples/fetch_stock.go 005930
package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"os"
	"regexp"
	"time"
)

const (
	baseURL   = "https://aikstockdata.com/data/public"
	userAgent = "aikstockdata-go-example/1.0 (+https://github.com/na77tech-creator/aikstockdata)"
)

var tickerRe = regexp.MustCompile(`^\d{6}$`)

type Quote struct {
	Close  *float64 `json:"close"`
	Volume *int64   `json:"volume"`
	AsOf   string   `json:"as_of"`
}

type StockSnapshot struct {
	Code   string   `json:"code"`
	Name   string   `json:"name"`
	NameKo string   `json:"name_ko"`
	NameEn string   `json:"name_en"`
	Quote  *Quote   `json:"quote"`
	Close  *float64 `json:"close"`
	Volume *int64   `json:"volume"`
}

func formatFloat(v *float64) string {
	if v == nil {
		return "n/a"
	}
	return fmt.Sprintf("%.2f", *v)
}

func formatInt(v *int64) string {
	if v == nil {
		return "n/a"
	}
	return fmt.Sprintf("%d", *v)
}

func main() {
	ticker := "005930"
	if len(os.Args) > 1 {
		ticker = os.Args[1]
	}
	if !tickerRe.MatchString(ticker) {
		fmt.Fprintf(os.Stderr, "invalid 6-digit KRX ticker: %q\n", ticker)
		os.Exit(2)
	}

	url := fmt.Sprintf("%s/s/%s.json", baseURL, ticker)
	client := &http.Client{Timeout: 15 * time.Second}

	req, err := http.NewRequest(http.MethodGet, url, nil)
	if err != nil {
		fmt.Fprintf(os.Stderr, "failed to create request: %v\n", err)
		os.Exit(1)
	}
	req.Header.Set("User-Agent", userAgent)
	req.Header.Set("Accept", "application/json")

	resp, err := client.Do(req)
	if err != nil {
		fmt.Fprintf(os.Stderr, "request failed: %v\n", err)
		os.Exit(1)
	}
	defer resp.Body.Close()

	if resp.StatusCode != http.StatusOK {
		fmt.Fprintf(os.Stderr, "unexpected HTTP status: %d\n", resp.StatusCode)
		os.Exit(1)
	}

	var snap StockSnapshot
	if err := json.NewDecoder(resp.Body).Decode(&snap); err != nil {
		fmt.Fprintf(os.Stderr, "failed to decode JSON: %v\n", err)
		os.Exit(1)
	}

	// Live s/{code}.json nests the quote under "quote"; fall back to top-level fields.
	closeVal := snap.Close
	volumeVal := snap.Volume
	if snap.Quote != nil {
		if snap.Quote.Close != nil {
			closeVal = snap.Quote.Close
		}
		if snap.Quote.Volume != nil {
			volumeVal = snap.Quote.Volume
		}
	}

	code := snap.Code
	if code == "" {
		code = ticker
	}
	name := snap.Name
	if name == "" {
		name = snap.NameKo
	}
	if name == "" {
		name = snap.NameEn
	}
	if name == "" {
		name = "n/a"
	}

	fmt.Printf("ticker: %s\n", code)
	fmt.Printf("name:   %s\n", name)
	fmt.Printf("close:  %s\n", formatFloat(closeVal))
	fmt.Printf("volume: %s\n", formatInt(volumeVal))
	fmt.Println("source: https://aikstockdata.com/ (non-commercial, attribution)")
}
